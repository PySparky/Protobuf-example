# Provenance and license scope

## Original PySparky work

The original example was added in two commits on 2025-10-03. Both commits
record Cenz Wong's GitHub noreply author identity, and the repository history
contains no other contributor identity. The file-level grant was reviewed for
LIC-006; the root [LICENSE](LICENSE) applies MIT to the original schemas and
Python examples and to the independently authored updates in LEARN-004.
Notebook and ignore-template exceptions are documented below. Commit metadata
is recorded as provenance, not treated by itself as proof of rights.

The root `person.proto` and `native-python/person.proto` define the same
`tutorial.Person` schema. The checked-in generated artifacts are derived only
from those repository-owned schemas:

| Artifact | Input schema | Generator | SHA-256 |
|---|---|---|---|
| `person.desc` | `person.proto` | `protoc` 29.6 | `8f5313f5cf30ecc5ff62525d0ebcb0ed57857abc8fed4d4f66c999c4ebdc4965` |
| `native-python/gen/person_pb2.py` | `native-python/person.proto` | `protoc` 29.6; Python runtime version 5.29.6 | `84ed90b6419b33e8265f117999fea4bc95b7c626083ed65744749b8c1e5c25a3` |

The exact compiler is pinned as
`aqua:protocolbuffers/protobuf/protoc = "29.6"` in [mise.toml](mise.toml).
Run `mise run generate` to create both files, or `mise run generate-check` to
compare fresh output with the checked-in artifacts. The effective commands
from the repository root are:

```bash
protoc --proto_path=. --include_imports \
  --descriptor_set_out=person.desc person.proto
(cd native-python && protoc --proto_path=. --python_out=gen person.proto)
```

The baseline descriptor hash is unchanged after regeneration with protoc
29.6. The generated Python module was regenerated because the prior compiler
version was not recoverable from its metadata. Protocol Buffers documents
that generated code is owned by the owner of its input file; the Python
runtime itself remains a separately installed dependency and is not vendored.

## Apache Spark notebook content

The pre-existing `example.ipynb` contains copied/adapted Protobuf documentation
and test-fixture material from Apache Spark 4.0.1, including a serialized
descriptor and Spark's connector test schema. It remains under Apache-2.0 and
is excluded from the root MIT grant. Its upstream attribution and license copy
are in [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md) and
[LICENSE-APACHE-2.0](LICENSE-APACHE-2.0). The LEARN-004 synthetic example is
separate original PySparky work and uses Spark 3.5.8.

## Existing ignore template

The existing `.gitignore` includes GitHub's Python ignore-template material.
Its exact source revision is unknown. It remains outside the repository MIT
grant under its upstream CC0-1.0 provenance, as documented in
[THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).

## Project metadata

The repository-level `AGENTS.md` is original operating guidance based on
PySparky issue #11 and the owner's one-board decision. It does not alter the
notebook's Apache-2.0 terms or the `.gitignore` CC0-1.0 scope.

`pyproject.toml` records MIT for the non-packaged development project and
includes `LICENSE`; `tool.uv.package = false` prevents this example repository
from being treated as a Python distribution. No wheel, sdist, or PyPI release
is produced. The tag-triggered license consistency workflow checks the
metadata, dependency notices, and generated-file hashes when a `v*` tag is
pushed; a workflow result is not a substitute for any repository protection
rules.
