import random

def roll_dice() -> None:
    wynik = random.randint(1, 6)
    print(f"Wyrzuciles wynik {wynik}")

    if wynik == 6:
        print("Gratulacje, wygrales!")


for _ in range(20):
    roll_dice()
