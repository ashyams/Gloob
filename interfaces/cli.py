import time
import threading
import os


def clear():
    os.system("cls" if os.name == "nt" else "clear")

# ░M░Y░ ░G░L░O░O░B░ ░I░N░ ░B░I░O░
def bar(value: float, length: int = 20) -> str:
    filled = int((value / 100) * length)
    return "█" * filled + "░" * (length - filled)


def display(pet):
    print(f"\n[{pet.name}]")
    print(f"Hunger:    {round(pet.hunger):3} {bar(pet.hunger)}")
    print(f"Energy:    {round(pet.energy):3} {bar(pet.energy)}")
    print(f"Happiness: {round(pet.happiness):3} {bar(pet.happiness)}")
    print(f"Health:    {round(pet.health):3} {bar(pet.health)}")
    print("\nCommands: feed | play | sleep | exit\n")


def input_loop(engine):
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
            print("Unknown command")


def run_cli(engine):
    thread = threading.Thread(target=input_loop, args=(engine,), daemon=True)
    thread.start()

    last_time = time.time()

    while engine.pet.alive:
        current_time = time.time()
        delta_time = current_time - last_time
        last_time = current_time

        engine.update(delta_time)

        clear()
        display(engine.pet)

        time.sleep(1)

    clear()
    print("Gloob is dead. Bear this cross.")
