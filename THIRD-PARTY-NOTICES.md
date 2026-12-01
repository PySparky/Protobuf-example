# Third-party notices

This repository keeps the original PySparky code and documentation under MIT
while preserving the third-party material listed below under its own terms.
Project dependencies are installed separately; their implementation files are
not copied into this repository.

## Apache Spark Protobuf notebook

The pre-existing `example.ipynb` contains copied/adapted Protobuf documentation
and test-fixture material from Apache Spark 4.0.1. The relevant source is
[Spark v4.0.1 Protobuf functions](https://github.com/apache/spark/blob/v4.0.1/python/pyspark/sql/protobuf/functions.py)
and the notebook also references Spark's upstream connector test schema at
`connector/protobuf/src/test/resources/protobuf/pyspark_test.proto`. The
notebook remains under Apache-2.0 and is not covered by the root MIT grant.
The upstream notice is: Apache Spark, Copyright 2014 and onwards The Apache
Software Foundation; this product includes software developed at The Apache
Software Foundation. A copy of the Apache License, Version 2.0 is provided in
[LICENSE-APACHE-2.0](LICENSE-APACHE-2.0). Spark's source license is available
at [Spark v4.0.1 LICENSE](https://github.com/apache/spark/blob/v4.0.1/LICENSE).

The separately installed PySpark 3.5.8 package is Apache-2.0. Its matching
Maven connector is `org.apache.spark:spark-protobuf_2.12:3.5.8`; Spark's
[3.5.8 guide](https://spark.apache.org/docs/3.5.8/sql-data-sources-protobuf.html)
documents the coordinate. Spark and the connector are external runtime
dependencies, not vendored files.

## Protocol Buffers compiler, generated code, and runtime

The pinned `protoc` 29.6 compiler is distributed under the Protocol Buffers
project's BSD 3-Clause license. It is a mise-managed code-generation tool and
is not checked into this repository. Its generated Python source is derived
from the repository's own MIT-licensed `native-python/person.proto`; upstream
states that generated code is owned by the owner of the input file. The
separately installed Python runtime `protobuf==5.29.6` is BSD-3-Clause and is
not copied into the repository. See the [Protocol Buffers v29.6 license](https://github.com/protocolbuffers/protobuf/blob/v29.6/LICENSE)
and the generated artifact hashes in [PROVENANCE.md](PROVENANCE.md).

The Python project lock also includes these separately installed development
and test tools. Versions are read from `uv.lock`; the release-tag license
check compares those lock versions and SPDX identifiers with these notices:

- `pyspark==3.5.8` — Apache-2.0 ([Spark v3.5.8 LICENSE](https://github.com/apache/spark/blob/v3.5.8/LICENSE))
- `py4j==0.10.9.9` — BSD-3-Clause ([Py4J LICENSE.txt](https://github.com/py4j/py4j/blob/master/LICENSE.txt))
- `protobuf==5.29.6` — BSD-3-Clause ([Protocol Buffers v29.6 LICENSE](https://github.com/protocolbuffers/protobuf/blob/v29.6/LICENSE))
- `pytest==8.4.2` — MIT ([pytest v8.4.2 LICENSE](https://github.com/pytest-dev/pytest/blob/8.4.2/LICENSE))
- `ruff==0.14.14` — MIT ([Ruff v0.14.14 LICENSE](https://github.com/astral-sh/ruff/blob/0.14.14/LICENSE))

## GitHub Python ignore template

The existing `.gitignore` contains material from the Python template in
[github/gitignore](https://github.com/github/gitignore), whose templates are
identified as CC0-1.0. The file remains outside the repository MIT grant. Its
exact copied revision is unknown.
