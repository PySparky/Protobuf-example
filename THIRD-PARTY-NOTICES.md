# Third-party notices

## Apache Spark Protobuf example

The existing example.ipynb contains a copied/adapted Protobuf documentation example and serialized test-fixture descriptor from Apache Spark 4.0.1. The relevant upstream source is [python/pyspark/sql/protobuf/functions.py at Spark v4.0.1](https://github.com/apache/spark/blob/v4.0.1/python/pyspark/sql/protobuf/functions.py). Apache Spark is distributed under Apache-2.0; the notebook remains under that license and is not covered by the root MIT grant. The upstream notice is: Apache Spark, Copyright 2014 and onwards The Apache Software Foundation; this product includes software developed at The Apache Software Foundation. A copy of the Apache License, Version 2.0 is provided in LICENSE-APACHE-2.0.

The notebook also references the upstream connector test schema path connector/protobuf/src/test/resources/protobuf/pyspark_test.proto. No Spark runtime implementation is vendored.

## Protocol Buffers generated code

The checked-in generated Python module imports google.protobuf from the separately installed runtime; it does not include the Protobuf support library. The module is generated from the repository's own person.proto schema. The upstream Protobuf project states that generated code is owned by the owner of its input file; the separately installed runtime retains its own license. See https://github.com/protocolbuffers/protobuf/blob/main/LICENSE.

## GitHub Python ignore template

The existing .gitignore contains material from the Python template in [github/gitignore](https://github.com/github/gitignore), whose templates are identified as CC0-1.0. The file remains outside the repository MIT grant. Its exact copied revision is unknown.
