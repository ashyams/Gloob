import time
import threading
from interfaces.cli import run_cli

from pet.model import Pet
from pet.interactions import GameEngine


def input_loop(engine: GameEngine):
    while engine.pet.alive:
        command = input().strip().lower()

        if command == "feed":
            engine.feed()
        elif command == "play":
            engine.play()
        elif command == "sleep":
            engine.sleep()
        elif command == "exit":
            engine.pet.alive = False
        else:
            print("Commands: feed | play | sleep | exit")


def main():
    pet = Pet("Gloob")
    engine = GameEngine(pet)
    run_cli(engine)

    thread = threading.Thread(target=input_loop, args=(engine,), daemon=True)
    thread.start()

    last_time = time.time()

    while pet.alive:
        current_time = time.time()
        delta_time = current_time - last_time
        last_time = current_time

        engine.update(delta_time)

        print(
            f"Hunger: {round(pet.hunger)} | "
            f"Energy: {round(pet.energy)} | "
            f"Happiness: {round(pet.happiness)} | "
            f"Health: {round(pet.health)}"
        )

        time.sleep(1)

    print("Gloob is dead. Bear this cross.")


if __name__ == "__main__":
    main()
