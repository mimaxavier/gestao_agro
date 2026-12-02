import pytest
from freezegun import freeze_time
import logging

from database.init_database import init_database


@pytest.fixture
def test_db_path(tmp_path):
    db_path = tmp_path / "test_farm.db"

    init_database(str(db_path))

    return str(db_path)


@pytest.fixture(autouse=True)
def congelar_tempo():
    with freeze_time("2026-06-23"):
        yield


logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s - %(message)s"
)