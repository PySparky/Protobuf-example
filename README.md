# Protobuf with PySpark

This repository shows a local, synthetic-data round trip between a PySpark
`DataFrame` and a Protocol Buffers binary column. The Spark transformation is
lazy; the command-line example calls `show()` to execute it.

## Verified environment

The checked environment is Python 3.10.22 or 3.11.18, Temurin Java 17.0.21.1+2,
PySpark 3.5.8, Scala 2.12, and Protocol Buffers compiler 29.6. Spark's Protobuf
module is an external Maven dependency, pinned to
`org.apache.spark:spark-protobuf_2.12:3.5.8`. The coordinate follows the
[Apache Spark 3.5.8 Protobuf guide](https://spark.apache.org/docs/3.5.8/sql-data-sources-protobuf.html).

## Setup and run

Install the exact tools from [mise.toml](mise.toml), then sync the locked Python
development environment:

```bash
mise install
uv sync --locked
```

Run the local example and integration tests:

```bash
uv run --locked python main.py
uv run --locked pytest
```

The first Spark run downloads the pinned connector and its Maven dependencies.
It uses only the synthetic rows in `main.py`; no Kafka, cloud service, or
production Spark session is configured. `create_synthetic_people()` and
`round_trip_people()` can also be imported without starting Spark or executing
an action.

## Regenerate the Protobuf files

`person.desc` is generated from the root `person.proto`. The Python message
module is generated from `native-python/person.proto`. The two source schemas
are kept identical. The generator script rejects any compiler other than the
version pinned in `mise.toml` and supports both generation and drift checking:

```bash
mise run generate
mise run generate-check
```

To run the separate generated-Python example:

```bash
uv run --locked python native-python/main.py
```

The compiler commands, exact compiler version, input schemas, and SHA-256 hashes
of the checked-in generated files are recorded in [PROVENANCE.md](PROVENANCE.md).

## Notebook and license scope

Original PySparky source and documentation, including both `.proto` schemas and
their generated outputs, are licensed under MIT; see [LICENSE](LICENSE) and
[PROVENANCE.md](PROVENANCE.md). The pre-existing `example.ipynb` contains
Apache Spark example material and remains Apache-2.0 under
[LICENSE-APACHE-2.0](LICENSE-APACHE-2.0). The existing `.gitignore` template
material remains CC0-1.0. See [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)
for external tools and dependency notices. `pyproject.toml` records MIT for
this non-packaged development project; this repository does not publish a
Python distribution.
