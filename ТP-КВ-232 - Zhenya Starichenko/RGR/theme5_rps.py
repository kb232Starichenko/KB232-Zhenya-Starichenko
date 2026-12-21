import random

CHOICES = ["rock", "scissor", "paper"]

def winner(player, comp):
    """Визначає переможця: камінь б'є ножиці, ножиці б'ють папір, папір б'є камінь."""
    if player == comp:
        return "draw"
    rules = {
        ("rock", "scissor"),
        ("scissor", "paper"),
        ("paper", "rock")
    }
    if (player, comp) in rules:
        return "player"
    return "computer"

def main():
    print("=== Гра 'Камінь, ножиці, папір' ===")
    print("Варіанти: rock, scissor, paper")

    while True:
        player = input("\nВаш вибір (rock / scissor / paper) або 'x' для виходу: ").strip().lower()
        if player in ("x", "exit"):
            print("Вихід із гри.")
            break
        if player not in CHOICES:
            print("Помилка: введіть 'rock', 'scissor' або 'paper'.")
            continue

        comp = random.choice(CHOICES)
        print(f"Ваш вибір: {player}")
        print(f"Комп'ютер: {comp}")

        result = winner(player, comp)
        if result == "draw":
            print("Результат: нічия")
        elif result == "player":
            print("Результат: ви перемогли!")
        else:
            print("Результат: переміг комп'ютер.")

if __name__ == "__main__":
    main()