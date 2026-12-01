"""Run a synthetic, local PySpark Protobuf round trip."""

from pathlib import Path

from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F
from pyspark.sql import types as T
from pyspark.sql.protobuf.functions import from_protobuf, to_protobuf

# Spark 3.5.8 documents the external module with Scala binary version 2.12.
SPARK_PROTOBUF_COORDINATE = "org.apache.spark:spark-protobuf_2.12:3.5.8"
MESSAGE_NAME = "tutorial.Person"
DESCRIPTOR_PATH = Path(__file__).resolve().with_name("person.desc")

PERSON_SCHEMA = T.StructType(
    [
        T.StructField("id", T.StringType(), nullable=False),
        T.StructField("name", T.StringType(), nullable=True),
        T.StructField("age", T.IntegerType(), nullable=True),
        T.StructField(
            "home",
            T.StructType(
                [
                    T.StructField("line1", T.StringType(), nullable=True),
                    T.StructField("city", T.StringType(), nullable=True),
                    T.StructField("country", T.StringType(), nullable=True),
                ]
            ),
            nullable=True,
        ),
        T.StructField("emails", T.ArrayType(T.StringType()), nullable=True),
        T.StructField("tags", T.MapType(T.StringType(), T.StringType()), nullable=True),
    ]
)

SYNTHETIC_ROWS = [
    {
        "id": "p1",
        "name": "Alice",
        "age": 30,
        "home": {"line1": "1 King St", "city": "London", "country": "UK"},
        "emails": ["alice@example.test", "a.work@example.test"],
        "tags": {"role": "engineer", "team": "data"},
    },
    {
        "id": "p2",
        "name": "Bob",
        "age": 28,
        "home": {"line1": "5 Queen Rd", "city": "Leeds", "country": "UK"},
        "emails": [],
        "tags": {},
    },
]


def create_synthetic_people(spark: SparkSession) -> DataFrame:
    """Create two deterministic rows using the schema from ``person.proto``."""
    return spark.createDataFrame(SYNTHETIC_ROWS, schema=PERSON_SCHEMA)


def round_trip_people(
    people: DataFrame, descriptor_path: str | Path = DESCRIPTOR_PATH
) -> DataFrame:
    """Encode each row as Protobuf bytes, then decode it back to a struct."""
    person_struct = people.select(F.struct(*people.columns).alias("person"))
    encoded = person_struct.select(
        to_protobuf(F.col("person"), MESSAGE_NAME, str(descriptor_path)).alias(
            "payload"
        )
    )
    decoded = encoded.select(
        from_protobuf(F.col("payload"), MESSAGE_NAME, str(descriptor_path)).alias(
            "person"
        )
    )
    return decoded.select("person.*")


def create_local_spark_session(*, ivy_cache: str | Path | None = None) -> SparkSession:
    """Create a local Spark session with the version-matched Protobuf connector."""
    builder = (
        SparkSession.builder.master("local[1]")
        .appName("PySparky Protobuf Example")
        .config("spark.jars.packages", SPARK_PROTOBUF_COORDINATE)
        .config("spark.sql.shuffle.partitions", "1")
        .config("spark.sql.session.timeZone", "UTC")
    )
    if ivy_cache is not None:
        builder = builder.config("spark.jars.ivy", str(ivy_cache))
    return builder.getOrCreate()


def main() -> None:
    spark = create_local_spark_session()
    try:
        round_trip_people(create_synthetic_people(spark)).orderBy("id").show(
            truncate=False
        )
    finally:
        spark.stop()


if __name__ == "__main__":
    main()
