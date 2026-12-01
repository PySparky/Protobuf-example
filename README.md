# Protobuf-example
This is the complete example of using Protobuf on PySpark


1. write the proto file
2. compile the proto file, Spark uses a descriptor file
```
# brew install protobuf

sudo apt-get update
sudo apt-get install -y protobuf-compiler
protoc --version
```

```
protoc \
  --proto_path=. \
  --include_imports \
  --descriptor_set_out=person.desc \
  person.proto
```

you don't need pb2 to parse the data

## License

Original PySparky files are licensed under the MIT License; see [LICENSE](LICENSE). The existing example notebook contains material from Apache Spark's Protobuf example and remains under Apache-2.0, with a copy of that license in [LICENSE-APACHE-2.0](LICENSE-APACHE-2.0). The existing .gitignore template remains under CC0-1.0. See [PROVENANCE.md](PROVENANCE.md) and [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md) for the file-level scope.
