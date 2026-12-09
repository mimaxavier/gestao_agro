from repositories.vaccineapplicationrecord_repository import VaccineApplicationRepository
from models.vaccineapplicationrecord import VaccineApplication
from datetime import date
from repositories.animal_repository import AnimalRepository
from models.animal import Animal
from enums.VaccineName import VaccineName
from database.connection import get_connection
import pytest
import sqlite3

def test_save_vaccine(test_db_path):
    animal_repository = AnimalRepository(db_path=test_db_path)

    vaccine_repository = VaccineApplicationRepository(db_path=test_db_path)

    animal = Animal("bovine", "23/05/2024", 300)
    animal_repository.save(animal)

    vaccine001 = VaccineApplication(
        animal.id,
        VaccineName.BRUCELOSE,
        "30/07/2025"
    )

    vaccine_repository.save(vaccine001)

    assert vaccine001.id is not None

    result = vaccine_repository.get_by_id(vaccine001.id)

    assert result is not None
    assert result.animal_id == animal.id
    assert result.vaccine_name == VaccineName.BRUCELOSE
    assert result.apply_date == date(2025, 7, 30)

def test_getbyid(test_db_path, animal_cadastrado):
    vaccine_repository = VaccineApplicationRepository(db_path=test_db_path)

    vaccine002 = VaccineApplication(
        animal_cadastrado.id,
        VaccineName.RAIVA,
        "31/07/2025"
    )

    vaccine_repository.save(vaccine002)

    result = vaccine_repository.get_by_id(vaccine002.id)

    assert result is not None
    assert result.id == vaccine002.id
    assert result.animal_id == animal_cadastrado.id
    assert result.vaccine_name == VaccineName.RAIVA
    assert result.apply_date == date(2025, 7, 31)

def test_find_all(test_db_path, animal_cadastrado):
    vaccine_repository = VaccineApplicationRepository(db_path=test_db_path)
    animal_repository = AnimalRepository(db_path=test_db_path)

    animal02 = Animal("caprine", "09/02/2025", 400)
    animal_repository.save(animal02)

    vaccine001 = VaccineApplication(
        animal_cadastrado.id,
        VaccineName.BRUCELOSE,
        "30/07/2025"
    )

    vaccine002 = VaccineApplication(
        animal02.id,
        VaccineName.RAIVA,
        "31/07/2025"
    )

    vaccine_repository.save(vaccine001)
    vaccine_repository.save(vaccine002)

    result = vaccine_repository.find_all()

    vaccines_by_id = {
        vaccine.id: vaccine
        for vaccine in result
    }

    assert vaccines_by_id[vaccine001.id].animal_id == animal_cadastrado.id
    assert vaccines_by_id[vaccine001.id].vaccine_name == VaccineName.BRUCELOSE
    assert vaccines_by_id[vaccine001.id].apply_date == date(2025, 7, 30)

    assert vaccines_by_id[vaccine002.id].animal_id == animal02.id
    assert vaccines_by_id[vaccine002.id].vaccine_name == VaccineName.RAIVA
    assert vaccines_by_id[vaccine002.id].apply_date == date(2025, 7, 31)

    assert isinstance(result, list)

def test_update(test_db_path, animal_cadastrado):
    repository = VaccineApplicationRepository(db_path=test_db_path)

    vaccine003 = VaccineApplication(
        animal_cadastrado.id,
        VaccineName.BRUCELOSE,
        "01/08/2025"
    )

    repository.save(vaccine003)

    vaccine003.vaccine_name = VaccineName.RAIVA
    vaccine003.apply_date = date(2025, 8, 2)

    repository.update(vaccine003)

    result = repository.get_by_id(vaccine003.id)

    assert result is not None
    assert result.id == vaccine003.id
    assert result.animal_id == animal_cadastrado.id
    assert result.vaccine_name == VaccineName.RAIVA
    assert result.apply_date == date(2025, 8, 2)

def test_delete(test_db_path, animal_cadastrado):
    repository = VaccineApplicationRepository(db_path=test_db_path)

    # Create objects
    vaccine004 = VaccineApplication(animal_cadastrado.id, VaccineName.RAIVA, "23/03/2026")

    # Saving Objects
    repository.save(vaccine004)

    # Deleting
    repository.delete(vaccine004.id)

    # Get by id
    result = repository.get_by_id(vaccine004.id)

    # Result
    assert result is None

def test_database_should_reject_invalid_animal_id(test_db_path):
    repository = VaccineApplicationRepository(db_path=test_db_path)

    vaccine = VaccineApplication(
        999999,
        VaccineName.RAIVA,
        "28/09/2026"
    )

    repository = VaccineApplicationRepository()

    with pytest.raises(sqlite3.IntegrityError):
        repository.save(vaccine)