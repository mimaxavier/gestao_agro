from repositories.animal_repository import AnimalRepository
from models.animal import Animal
from datetime import date
from repositories.feedingrecord_repository import FeedingRecordRepository
from models.feedingrecord import FeedingRecord
from enums.FeedType import FeedType
from database.connection import get_connection
import pytest
import sqlite3


def test_save(test_db_path):
    repository = AnimalRepository(db_path=test_db_path)
    print(f"\nBANCO UTILIZADO: {test_db_path}")

    animal001 = Animal("bovine", "23/05/2024", 300)

    animal_id = repository.save(animal001)

    assert animal_id is not None


def test_get_by_id(test_db_path):
    repository = AnimalRepository(db_path=test_db_path)
    animal002 = Animal("suine", "22/01/2025", 100)
    animal_id = repository.save(animal002)

    animal = repository.get_by_id(animal_id)

    assert animal.species == "suine"
    assert animal.birth_date == date(2025, 1, 22)
    assert animal.weight == 100
    assert animal.id == animal_id

def test_findall(test_db_path):
    repository = AnimalRepository(db_path=test_db_path)
    animal015 = Animal("bovine", "25/04/2022", 300)
    animal016 = Animal("caprine", "15/02/2024", 250)

    repository.save(animal015)
    repository.save(animal016)

    animals = repository.find_all()

    assert isinstance(animals, list)

    animals_by_id = {animal.id: animal for animal in animals}

    assert animals_by_id[animal015.id].species == "bovine"
    assert animals_by_id[animal015.id].birth_date == date(2022, 4, 25)

    assert animals_by_id[animal016.id].species == "caprine"
    assert animals_by_id[animal016.id].birth_date == date(2024, 2, 15)

def test_update(test_db_path):
    repository = AnimalRepository(db_path=test_db_path)
    animal = Animal("suine", "12/09/2020", 156)
    animal_id = repository.save(animal)
    # altera algo
    animal.species = "bovine"
    animal.id = animal_id

    repository.update(animal)

    updated = repository.get_by_id(animal_id)

    assert updated.species == "bovine"

def test_delete(test_db_path):
    repository = AnimalRepository(db_path=test_db_path)
    #criação
    animal = Animal("suine", "12/09/2020", 156)

    #ação
    animal_id = repository.save(animal)
    repository.delete(animal_id)

    #resultado
    result = repository.get_by_id(animal_id)
    assert result is None

def test_database_should_not_allow_delete_animal_with_feeding_record(test_db_path):
    animal_repository = AnimalRepository(db_path=test_db_path)
    feeding_repository = FeedingRecordRepository(db_path=test_db_path)

    animal = Animal(
        species="Bovino",
        birth_date="20/01/2024",
        weight=450
    )

    animal_repository.save(animal)

    feeding = FeedingRecord(
        animal.id,
        FeedType.SILAGE,
        50,
        "28/09/2026 08:00"
    )

    feeding_repository.save(feeding)

    with pytest.raises(sqlite3.IntegrityError):
        animal_repository.delete(animal.id)