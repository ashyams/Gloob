from dataclasses import dataclass

@dataclass
class Pet:
    name: str
    hunger: int = 50
    energy: int = 50
    happiness: int = 50
    health: int = 100
    alive: bool = True

    def clamp(self) -> None:
        self.hunger = max(0, min(100, self.hunger))
        self.energy = max(0, min(100, self.energy))
        self.happiness = max(0, min(100, self.happiness))
        self.health = max(0, min(100, self.health))