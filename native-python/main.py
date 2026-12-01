"""Serialize and deserialize a synthetic message with generated Python code."""

from gen import person_pb2


def main() -> None:
    person = person_pb2.Person(
        id="p3",
        name="Carol",
        age=35,
        home=person_pb2.Address(line1="8 High St", city="York", country="UK"),
        emails=["carol@example.test"],
        tags={"role": "analyst"},
    )
    raw = person.SerializeToString()

    restored = person_pb2.Person()
    restored.ParseFromString(raw)
    assert restored == person
    print(restored)


if __name__ == "__main__":
    main()
