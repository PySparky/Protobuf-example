import hashlib
import sys
from pathlib import Path

import tomllib

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_TEXT = {
    "LICENSE": ("MIT License", "Permission is hereby granted, free of charge"),
    "README.md": (
        "Original PySparky source and documentation",
        "Apache-2.0",
        "CC0-1.0",
        "pyproject.toml",
    ),
    "PROVENANCE.md": (
        "MIT grant",
        "`protoc` 29.6",
        "person.desc",
        "native-python/gen/person_pb2.py",
        "CC0-1.0",
        "example.ipynb",
    ),
    "THIRD-PARTY-NOTICES.md": (
        "Protocol Buffers compiler",
        "spark-protobuf_2.12:3.5.8",
        "Apache-2.0",
        "BSD-3-Clause",
        "CC0-1.0",
        "Apache Spark",
    ),
    ".github/workflows/license-consistency.yml": (
        "tags:",
        '"v*"',
        "scripts/check_license_scope.py",
        "uv lock --check",
    ),
}

failures = []
contents = {}
for name, phrases in REQUIRED_TEXT.items():
    path = ROOT / name
    if not path.is_file():
        failures.append(f"missing required file: {name}")
        continue
    content = path.read_text(encoding="utf-8")
    contents[name] = content
    for phrase in phrases:
        if phrase not in content:
            failures.append(f"{name} is missing required license-scope text: {phrase}")

try:
    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
except (OSError, tomllib.TOMLDecodeError) as error:
    failures.append(f"could not parse pyproject.toml: {error}")
else:
    project = pyproject.get("project", {})
    if project.get("license") != "MIT":
        failures.append("pyproject.toml project.license must be MIT")
    if "LICENSE" not in project.get("license-files", []):
        failures.append("pyproject.toml project.license-files must include LICENSE")
    if pyproject.get("tool", {}).get("uv", {}).get("package") is not False:
        failures.append(
            "pyproject.toml must keep this example as a non-packaged project"
        )

try:
    lock = tomllib.loads((ROOT / "uv.lock").read_text(encoding="utf-8"))
except (OSError, tomllib.TOMLDecodeError) as error:
    failures.append(f"could not parse uv.lock: {error}")
else:
    locked_versions = {
        package["name"]: package["version"] for package in lock.get("package", [])
    }
    dependency_licenses = {
        "protobuf": "BSD-3-Clause",
        "pyspark": "Apache-2.0",
        "py4j": "BSD-3-Clause",
        "pytest": "MIT",
        "ruff": "MIT",
    }
    notices = contents.get("THIRD-PARTY-NOTICES.md", "")
    for name, license_id in dependency_licenses.items():
        version = locked_versions.get(name)
        if version is None:
            failures.append(f"uv.lock is missing the noticed dependency {name}")
            continue
        notice = f"`{name}=={version}` — {license_id}"
        if notice not in notices:
            failures.append(f"THIRD-PARTY-NOTICES.md must include `{notice}`")

provenance = contents.get("PROVENANCE.md", "")
for artifact in ("person.desc", "native-python/gen/person_pb2.py"):
    path = ROOT / artifact
    if not path.is_file():
        failures.append(f"missing generated artifact: {artifact}")
        continue
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    record_exists = any(
        f"`{artifact}`" in line and digest in line for line in provenance.splitlines()
    )
    if not record_exists:
        failures.append(
            f"PROVENANCE.md does not record the current hash for {artifact}"
        )

if failures:
    for failure in failures:
        print(f"ERROR: {failure}", file=sys.stderr)
    raise SystemExit(1)

print("MIT metadata, generated-file provenance, and notices are consistent.")
