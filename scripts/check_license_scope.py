from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {
    "LICENSE": ("MIT License", "Permission is hereby granted, free of charge"),
    "LICENSE-APACHE-2.0": ("Apache License", "Version 2.0"),
    "README.md": ("Original PySparky files", "Apache-2.0", "CC0-1.0"),
    "PROVENANCE.md": ("MIT grant", "example.ipynb", "person.proto", "CC0-1.0"),
    "THIRD-PARTY-NOTICES.md": ("Apache Spark", "Copyright 2014 and onwards The Apache Software Foundation", "LICENSE-APACHE-2.0", "CC0-1.0", "google.protobuf"),
}

failures = []
for name, phrases in REQUIRED.items():
    path = ROOT / name
    if not path.is_file():
        failures.append(f"missing required file: {name}")
        continue
    content = path.read_text(encoding="utf-8")
    for phrase in phrases:
        if phrase not in content:
            failures.append(f"{name} is missing required license-scope text: {phrase}")

if failures:
    for failure in failures:
        print(f"ERROR: {failure}", file=sys.stderr)
    raise SystemExit(1)

print("MIT, Apache-2.0, and CC0 license scopes are documented consistently.")
