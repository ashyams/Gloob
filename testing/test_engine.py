import pytest

from pet.model import Pet
from pet.interactions import GameEngine


# decay

def test_hunger_increase():
    pet = Pet("Test")
    engine = GameEngine(pet)

    initial = pet.hunger
    engine.update(100.0)

    assert pet.hunger > initial


def test_energy_decrease():
    pet = Pet("Test")
    engine = GameEngine(pet)

    initial = pet.energy
    engine.update(100.0)

    assert pet.energy < initial


def test_happiness_decrease():
    pet = Pet("Test")
    engine = GameEngine(pet)

    initial = pet.happiness
    engine.update(100.0)

    assert pet.happiness < initial


# critical

def test_health_decrease_crit():
    pet = Pet("Test", hunger=95.0, health=100.0)
    engine = GameEngine(pet)

    engine.update(10.0)

    assert pet.health < 100.0


def test_health_decrease_crit():
    pet = Pet("Test", energy=5.0, health=100.0)
    engine = GameEngine(pet)

    engine.update(10.0)

    assert pet.health < 100.0


def test_health_decrease_depressed():
    pet = Pet("Test", happiness=5.0, health=100.0)
    engine = GameEngine(pet)

    engine.update(10.0)

    assert pet.health < 100.0


# gloob fucking DIES

def test_pet_dies_when_health_reaches_zero():
    pet = Pet("Test", hunger=95.0, health=1.0)
    engine = GameEngine(pet)

    engine.update(10.0)

    assert pet.alive is False


# interactions

def test_feed_reduces_hunger():
    pet = Pet("Test", hunger=80.0)
    engine = GameEngine(pet)

    engine.feed()

    assert pet.hunger < 80.0


def test_play_increases_happiness():
    pet = Pet("Test", happiness=20.0)
    engine = GameEngine(pet)

    engine.play()

    assert pet.happiness > 20.0


def test_sleep_increases_energy():
    pet = Pet("Test", energy=20.0)
    engine = GameEngine(pet)

    engine.sleep()

    assert pet.energy > 20.0


# number clamping

def test_stats_clamped_to_max():
    pet = Pet("Test", hunger=200.0)
    pet.clamp()
    assert pet.hunger == 100.0


def test_stats_clamped_to_min():
    pet = Pet("Test", energy=-50.0)
    pet.clamp()
    assert pet.energy == 0.0


# long game sesh

def test_long_term_simulation_progresses_reasonably():
    pet = Pet("Test")
    engine = GameEngine(pet)

    engine.update(600.0)  # simulate 10 minutes

    assert pet.hunger > 50.0
    assert pet.energy < 50.0
    assert pet.alive is True
