# Provenance and license scope

## Original PySparky work

The complete repository history is two commits: fbdb34e1fae23b573de477afb2097653b2373b83 (2025-10-03) and 4542a136fc4c170dacf247d8826088dd1d0261ef (2025-10-03). Both record Cenz Wong's GitHub noreply author identity, and no other contributor identity appears in the history. Reviewed 2026-12-01. The original person.proto schemas, PySpark example, and native Python example were reviewed in their complete repository history. No third-party implementation source is vendored in those files.

The MIT grant covers the original schemas, person.desc generated from the included schema, native-python/gen/person_pb2.py generated from the included schema, main.py, native-python/main.py, README content written for this repository, and the license checker, workflow, and provenance documentation.

The Protocol Buffer compiler's generated-code notice states that generated code is owned by the owner of the input file. The checked-in schemas are the inputs for the generated Python and descriptor files. The generated Python imports the separately installed google.protobuf runtime; the runtime implementation is not copied into this repository. The upstream notice is in the Protocol Buffers project LICENSE: https://github.com/protocolbuffers/protobuf/blob/main/LICENSE. The protoc version used for the checked-in generated files is not recoverable from their metadata.

## Apache Spark notebook content

The existing example.ipynb includes Protobuf documentation/test-fixture material from Apache Spark, including a serialized descriptor and an example referencing Spark's connector test schema. The notebook is explicitly excluded from the MIT grant and retains Apache-2.0 licensing. See the attribution and license copy in THIRD-PARTY-NOTICES.md and LICENSE-APACHE-2.0.

## Existing ignore template

The existing .gitignore contains GitHub's Python ignore-template material. Its exact source revision is unknown. It is excluded from the MIT grant and retains its upstream CC0-1.0 provenance.

## Package metadata

This repository has no pyproject.toml, Python distribution metadata, or released package. No package or release workflow is created by this license-only change.
