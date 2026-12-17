import random

CHARS = ["Вредная девочка", "Мальчик из леса", "Биоволк", "3 суперкачка", "Бабушка", "Петух"]
ITEMS = {"Зелье ХП": 2, "Зелье МП": 2}
OUTCOMES = [
    (2, "эпик фейл", -5, -2),
    (5, "фейл", -2, -1),
    (16, "попал", 0, 1),
    (19, "крит (удача)", 2, 2),
    (999, "эпик крит", 5, 3),
]
def ask_num(prompt, max_val, min_val=1):
    while True:
        s = input(prompt).strip()
        if s.isdigit() and min_val <= int(s) <= max_val:
            return int(s)
        print(f"Ошибка: введите число от {min_val} до {max_val}.")
def main():
    print("Выбор персонажа:")
    for i, c in enumerate(CHARS, 1):
        print(f"{i}. {c}")
    hero = CHARS[ask_num("Номер: ", len(CHARS)) - 1]

    points = 10
    hp = ask_num(f"Очки в ХП (осталось {points}): ", points, 0)
    points -= hp
    mp = ask_num(f"Очки в МП (осталось {points}): ", points, 0)
    luck = points - mp
    print(f"Удача получила остаток очков: {luck}")

    hp += 10
    mp += 5
    inv = ITEMS.copy()
    ach = []

    for step in range(1, 11):
        print(f"\n--- Шаг {step}/10 | ХП: {hp}, МП: {mp}, Удача: {luck} ---")
        print("1. Действовать\n2. Использовать предмет")
        if ask_num("Выбор: ", 2) == 2:
            avail = [k for k, v in inv.items() if v > 0]
            if avail:
                for i, name in enumerate(avail, 1):
                    print(f"{i}. {name} ({inv[name]} шт.)")
                item = avail[ask_num("Предмет: ", len(avail)) - 1]
                inv[item] -= 1
                if item == "Зелье ХП":
                    hp += 5
                else:
                    mp += 4
                print(f"Использовано: {item} (ХП: {hp}, МП: {mp})")
            else:
                print("Инвентарь пуст.")
        roll = random.randint(1, 21)
        mod = luck // 2
        total = roll + mod
        for limit, name, d_hp, d_mp in OUTCOMES:
            if total <= limit:
                hp = max(0, hp + d_hp)
                mp = max(0, mp + d_mp)
                print(f"Бросок {roll} + {mod} = {total} -> {name} (ХП {d_hp:+d}, МП {d_mp:+d})")
                if name == "эпик крит" and "Эпик крит" not in ach:
                    ach.append("Эпик крит")
                if name == "эпик фейл" and "Эпик фейл" not in ach:
                    ach.append("Эпик фейл")
                break

        if hp <= 0:
            print("Вы проиграли!")
            break
    else:
        ach.append("Прошёл 10 шагов")

    print("\n=== Итог ===")
    print(f"Герой: {hero} | ХП: {hp}, МП: {mp}, Удача: {luck}")
    print("Ачивки:", ", ".join(ach) if ach else "нет")

if __name__ == "__main__":
    main()
