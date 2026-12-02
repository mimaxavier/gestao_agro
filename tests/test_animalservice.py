from models.animal import Animal
from services.animal_service import AnimalService
from repositories.animal_repository import AnimalRepository
from datetime import date, datetime
import pytest

def test_register_animal():
      # Create a new object
    animal001 = Animal("bovine", "24/02/2025", 300)

    # Create a service 
    service001 = AnimalService()

    # Saving new object with service
    service001.register(animal001)

    # Result
    assert animal001 is not None

def test_getbyid_animal():
    # Create a new object
    animal003 = Animal("Bubaline", "28/03/2026", 81)

    # Create a service
    service003 = AnimalService()

    # Saving a new object with service
    service003.register(animal003)

    # Getting by id
    animal = service003.get_by_id(animal003.id)

    # Result
    assert animal.species == "Bubaline"
    assert animal.birth_date == date(2026, 3, 28)
    assert animal.weight == 81

def test_findall_animals():
    # Arrange
    animal014 = Animal("Suine", "24/01/2026", 100)
    animal017 = Animal("Caprine", "10/12/2025", 250)

    service012 = AnimalService()

    service012.register(animal014)
    service012.register(animal017)

    # Act
    animals = service012.findall()

    # Assert
    assert isinstance(animals, list)

    animals_by_id = {animal.id: animal for animal in animals}

    assert animals_by_id[animal014.id].species == "Suine"
    assert animals_by_id[animal014.id].birth_date == date(2026, 1, 24)

    assert animals_by_id[animal017.id].species == "Caprine"
    assert animals_by_id[animal017.id].birth_date == date(2025, 12, 10)

def test_update_animal():
        # Create a new object
        animal002 = Animal("Suine", "25/03/2026", 80)

        # Create a service
        service002 = AnimalService()

        # Saving a new object with service
        service002.register(animal002)

        # Create new attributes
        animal002.species = "Caprine"
        animal002.birth_date = date(2026, 3, 27)

        # Updating
        service002.update(animal002)

        # Getting by id
        animal = service002.get_by_id(animal002.id)

        # Result
        assert animal.species == "Caprine"
        assert animal.birth_date == date(2026, 3, 27)



def test_remove_animal():
    # Create a new object
    animal004 = Animal("Bovine", "30/03/2026", 100)
    
    # Create a service
    service004 = AnimalService()

    # Saving a new object with service
    service004.register(animal004)

    # Removing
    service004.remove(animal004.id)

    # Getting by id
    animal = service004.get_by_id(animal004.id)

    # Result
    assert animal is None




def test_not_update_inexistent_register():
    # Create an object
    animal022 = Animal("Bovine", "27/01/2026", 100)
    service022 = AnimalService()
    service022.register(animal022)
    service022.remove(animal022.id)

    # Results
    with pytest.raises(ValueError) as exc_info:
        service022.update(animal022)
    assert str(exc_info.value) == "O registro não existe!"

def test_if_object_is_ready_for_persistence():
    animal024 = Animal("Bovine", "28/01/2026", 150, 1)
    service023 = AnimalService()
        
    # Results
    with pytest.raises(ValueError) as exc_info:
        service023.register(animal024)
    assert str(exc_info.value) == "O registro já existe."

def test_update_only_species():
    animal028 = Animal("Bovine", "28/01/2026", 150)
    service029 = AnimalService()

    service029.register(animal028)

    animal028.species = "Caprine"

    service029.update(animal028)

    service029.get_by_id(animal028.id)

    assert animal028.species == "Caprine"
     
        




