import pyspark

print(pyspark.version.__version__)


from pyspark.sql import SparkSession
from pyspark.sql.functions import struct
from pyspark.sql.protobuf.functions import to_protobuf, from_protobuf
from pyspark.sql import types as T
from pyspark.sql import functions as F

from pyspark.sql import SparkSession


# Create SparkSession with Protobuf JAR
spark = (
    SparkSession.builder.appName("Protobuf Example")
    .config("spark.jars.packages", "org.apache.spark:spark-protobuf_2.13:4.0.0")
    .getOrCreate()
)


person_schema = T.StructType([
    T.StructField("id", T.StringType(), False),
    T.StructField("name", T.StringType(), True),
    T.StructField("age", T.IntegerType(), True),
    T.StructField("home", T.StructType([
        T.StructField("line1", T.StringType(), True),
        T.StructField("city", T.StringType(), True),
        T.StructField("country", T.StringType(), True),
    ]), True),
    T.StructField("emails", T.ArrayType(T.StringType()), True),
    T.StructField("tags", T.MapType(T.StringType(), T.StringType()), True),
])
rows = [
    {
        "id": "p1",
        "name": "Alice",
        "age": 30,
        "home": {"line1": "1 King St", "city": "London", "country": "UK"},
        "emails": ["alice@ex.com", "a@work.com"],
        "tags": {"role": "engineer", "dept": "data"}
    },
    {
        "id": "p2",
        "name": "Bob",
        "age": 28,
        "home": {"line1": "5 Queen Rd", "city": "Leeds", "country": "UK"},
        "emails": [],
        "tags": {}
    },
]

df = spark.createDataFrame(rows, schema=person_schema)

# to_protobuf expects a single struct column.
# If your data has multiple columns, wrap them into a struct first:
df_struct = df.select(F.struct(*df.columns).alias("person"))

BIN_COL = "person_bin"
DESC = "./person.desc"   # <-- update this path

df_encoded = df_struct.select(
    to_protobuf(F.col("person"), "tutorial.Person", DESC).alias(BIN_COL)
)

df_encoded.show(truncate=False)
# The column is binary (bytes) — ready to store to Kafka/S3/etc.

df_decoded = df_encoded.select(
    from_protobuf(F.col(BIN_COL), "tutorial.Person", DESC).alias("person")
)

df_roundtrip = df_decoded.select("person.*")
df_roundtrip.show(truncate=False)
df_roundtrip.printSchema()




# kdf = (spark.read
#        .format("kafka")
#        .option("kafka.bootstrap.servers", "broker:9092")
#        .option("subscribe", "people")
#        .load())

# decoded = kdf.select(
#     from_protobuf(F.col("value"), "tutorial.Person", DESC).alias("person")
# ).select("person.*")


# encoded = df.select(F.struct(*df.columns).alias("person")) \
#     .select(to_protobuf("person", "tutorial.Person", DESC).alias("value"))

# (encoded
#  .write
#  .format("kafka")
#  .option("kafka.bootstrap.servers", "broker:9092")
#  .option("topic", "people")
#  .save())

# # Write bytes to Parquet (binary column)
# df_encoded.write.mode("overwrite").parquet("/tmp/people_protobuf")

# # Later, read and decode
# bdf = spark.read.parquet("/tmp/people_protobuf")
# decoded = bdf.select(from_protobuf(F.col(BIN_COL), "tutorial.Person", DESC).alias("person")).select("person.*")


# # 8) Options you can pass (use when needed)
# decoded = df_encoded.select(
#     from_protobuf(
#         F.col(BIN_COL),
#         "tutorial.Person",
#         DESC,
#         {"ignoreUnknownFields": "true"}
#     ).alias("person")
# )
