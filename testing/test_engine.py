from pet.model import Pet
from pet.interactions import GameEngine

def test_feed_reduces_hunger():
    pet = Pet("Test")
    engine = GameEngine(pet)
    engine.feed()
    assert pet.hunger < 50

def test_pet_dies_when_health_zero():
    pet = Pet("Test", health=5)
    engine = GameEngine(pet)
    pet.hunger = 95
    engine.pass_time()
    assert pet.alive is False

def test_clamp_limits_values():
    pet = Pet("Test", hunger=150)
    pet.clamp()
    assert pet.hunger == 100
