from dataclasses import dataclass

@dataclass
class Pet:
    name: str
    hunger: float = 50.0
    energy: float = 50.0
    happiness: float = 50.0
    health: float = 100.0
    alive: bool = True

    def clamp(self) -> None:
        self.hunger = max(0, min(100.0, self.hunger))
        self.energy = max(0, min(100.0, self.energy))
        self.happiness = max(0, min(100.0, self.happiness))
        self.health = max(0, min(100.0, self.health))