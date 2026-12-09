import pytest
from freezegun import freeze_time
import logging
from repositories.animal_repository import AnimalRepository
from models.animal import Animal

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

@pytest.fixture
def animal_cadastrado(test_db_path):
    repository = AnimalRepository(db_path=test_db_path)

    animal = Animal("bovine", "23/05/2024", 300)
    repository.save(animal)

    return animal