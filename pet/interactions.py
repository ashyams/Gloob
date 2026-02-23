from pet.model import Pet


class GameEngine:
    HUNGER_RATE = 0.05
    ENERGY_RATE = 0.04
    HAPPINESS_RATE = 0.03

    CRITICAL_HUNGER = 90.0
    CRITICAL_ENERGY = 10.0
    CRITICAL_HAPPINESS = 10.0

    HEALTH_PENALTY_HUNGER = 0.7
    HEALTH_PENALTY_LOW_ENERGY = 0.4
    HEALTH_PENALTY_LOW_HAPPINESS = 0.3


    def __init__(self, pet: Pet):
        self.pet = pet

    # interact

    def feed(self) -> None:
        if not self.pet.alive:
            return
        self.pet.hunger -= 25.0
        self.pet.happiness += 5.0

    def play(self) -> None:
        if not self.pet.alive:
            return
        self.pet.happiness += 15.0
        self.pet.energy -= 10.0
        self.pet.hunger += 5.0

    def sleep(self) -> None:
        if not self.pet.alive:
            return
        self.pet.energy += 25.0
        self.pet.hunger += 10.0

    # decay

    def update(self, delta_time: float) -> None:
        if not self.pet.alive:
            return

        self.pet.hunger += self.HUNGER_RATE * delta_time
        self.pet.energy -= self.ENERGY_RATE * delta_time
        self.pet.happiness -= self.HAPPINESS_RATE * delta_time

        self._update_health(delta_time)
        self._finalize_state()

    # events

    def _update_health(self, delta_time: float) -> None:
        if self.pet.hunger > 90:
            self.pet.health -= 15 * delta_time
        if self.pet.energy < 10:
            self.pet.health -= 5 * delta_time
        if self.pet.happiness < 10:
            self.pet.health -= 5 * delta_time

    def _finalize_state(self) -> None:
        self.pet.clamp()
        if self.pet.health <= 0:
            self.pet.alive = False