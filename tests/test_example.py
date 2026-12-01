import subprocess
import sys
from pathlib import Path

import pytest

from main import create_local_spark_session, create_synthetic_people, round_trip_people

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="session")
def spark():
    session = create_local_spark_session(ivy_cache=ROOT / ".cache" / "spark-ivy")
    session.sparkContext.setLogLevel("ERROR")
    yield session
    session.stop()


def test_import_does_not_start_spark() -> None:
    result = subprocess.run(
        [
            sys.executable,
            "-c",
            "import main; from pyspark.sql import SparkSession; "
            "assert SparkSession.getActiveSession() is None",
        ],
        cwd=ROOT,
        capture_output=True,
        check=False,
        text=True,
    )
    assert result.returncode == 0, result.stderr


def test_synthetic_spark_protobuf_round_trip(spark) -> None:
    actual = [
        row.asDict(recursive=True)
        for row in round_trip_people(create_synthetic_people(spark))
        .orderBy("id")
        .collect()
    ]

    assert actual == [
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


def test_generated_python_example_round_trips() -> None:
    result = subprocess.run(
        [sys.executable, "native-python/main.py"],
        cwd=ROOT,
        capture_output=True,
        check=False,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    assert 'name: "Carol"' in result.stdout
