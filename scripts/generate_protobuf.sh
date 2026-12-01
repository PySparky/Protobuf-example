#!/usr/bin/env bash
set -euo pipefail

root_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
expected_protoc_version="libprotoc 29.6"
actual_protoc_version="$(protoc --version)"

if [[ "$actual_protoc_version" != "$expected_protoc_version" ]]; then
  printf 'Expected %s; found %s\n' "$expected_protoc_version" "$actual_protoc_version" >&2
  exit 1
fi

action="${1:-}"
if [[ "$action" != "--write" && "$action" != "--check" ]]; then
  printf 'Usage: %s --write|--check\n' "$0" >&2
  exit 2
fi

if ! cmp -s "$root_dir/person.proto" "$root_dir/native-python/person.proto"; then
  printf 'person.proto and native-python/person.proto must match\n' >&2
  exit 1
fi

temporary_dir="$(mktemp -d "${TMPDIR:-/tmp}/pysparky-protobuf.XXXXXXXX")"
trap 'rm -rf "$temporary_dir"' EXIT
mkdir -p "$temporary_dir/python"

(
  cd "$root_dir"
  protoc \
    --proto_path=. \
    --include_imports \
    --descriptor_set_out="$temporary_dir/person.desc" \
    person.proto
)
(
  cd "$root_dir/native-python"
  protoc \
    --proto_path=. \
    --python_out="$temporary_dir/python" \
    person.proto
)

if [[ "$action" == "--write" ]]; then
  cp "$temporary_dir/person.desc" "$root_dir/person.desc"
  cp "$temporary_dir/python/person_pb2.py" "$root_dir/native-python/gen/person_pb2.py"
  printf 'Generated person.desc and native-python/gen/person_pb2.py with %s\n' \
    "$actual_protoc_version"
  exit 0
fi

if ! cmp -s "$temporary_dir/person.desc" "$root_dir/person.desc"; then
  printf 'person.desc is stale; run mise run generate\n' >&2
  exit 1
fi
if ! cmp -s \
  "$temporary_dir/python/person_pb2.py" \
  "$root_dir/native-python/gen/person_pb2.py"; then
  printf 'native-python/gen/person_pb2.py is stale; run mise run generate\n' >&2
  exit 1
fi

printf 'Generated files match %s\n' "$actual_protoc_version"
