from random import choice

from alchemy import brew_menu, show_recipe_book
from data import INGREDIENTS, RECIPES
from inventory import (
    INGREDIENT_SLOTS, INGREDIENT_STACK, POTION_SLOTS, POTION_STACK,
    add_item, remove_item, show_inventory,
)
from market import evening_market
from menu import choose_item, read_number

DAYS = 6
GUILD_FEE = 100


def daily_delivery():
    basic = [name for name in RECIPES if RECIPES[name]["price"] < 10]
    premium = [name for name in RECIPES if RECIPES[name]["price"] >= 10]

    delivery = []
    for name in [choice(basic), choice(premium)]:
        for pair in RECIPES[name]["pairs"]:
            delivery.append(choice(pair))

    delivery.append(choice(INGREDIENTS))
    return delivery


def collect_delivery(delivery, ingredients):
    waiting = []
    for name in delivery:
        try:
            add_item(ingredients, name, 1, INGREDIENT_SLOTS, INGREDIENT_STACK)
        except ValueError:
            waiting.append(name)

    if waiting:
        print("Залишилися на столі до кінця дня:", ", ".join(waiting))
    return waiting


def discard_menu(ingredients):
    if not ingredients:
        print("Інвентар порожній.")
        return

    names = list(ingredients)
    options = [f"{name} × {ingredients[name]}" for name in names]
    index = choose_item(options, "Що викинути? ")
    if index is None:
        return

    name = names[index]
    quantity = read_number("Скільки одиниць викинути? ", 1, ingredients[name])

    try:
        remove_item(ingredients, name, quantity)
    except ValueError as error:
        print(error)
    else:
        print(f"Прибрано: {name} × {quantity}.")


def play():
    ingredients = {}
    potions = {}
    gold = 0

    print("ЛАБА 5. УЧЕНЬ АЛХІМІКА")
    print(f"Зароби {GUILD_FEE} монет за {DAYS} днів, щоб вступити до гільдії.")

    for day in range(1, DAYS + 1):
        print(f"\n=== ДЕНЬ {day}/{DAYS} | Монети: {gold}/{GUILD_FEE} ===")
        delivery = daily_delivery()
        print("Ранкова поставка:", ", ".join(delivery))
        waiting = collect_delivery(delivery, ingredients)

        while True:
            print("\n1. Інвентар")
            print("2. Книга рецептів")
            print("3. Зварити зілля")
            print("4. Викинути інгредієнт")
            print("5. Забрати решту поставки")
            print("6. Завершити день і відкрити ринок")
            command = read_number("Твій вибір: ", 1, 6)

            if command == 1:
                show_inventory(
                    "Інгредієнти", ingredients, INGREDIENT_SLOTS, INGREDIENT_STACK
                )
                show_inventory("Зілля", potions, POTION_SLOTS, POTION_STACK)
            elif command == 2:
                show_recipe_book(ingredients)
            elif command == 3:
                brew_menu(ingredients, potions)
            elif command == 4:
                discard_menu(ingredients)
            elif command == 5:
                if waiting:
                    waiting = collect_delivery(waiting, ingredients)
                    if not waiting:
                        print("Усю поставку забрано.")
                else:
                    print("На столі нічого немає.")
            else:
                gold = evening_market(potions, gold)
                if waiting:
                    print("Незабрані інгредієнти зіпсувалися.")
                break

        if gold >= GUILD_FEE:
            gold -= GUILD_FEE
            print("\nПЕРЕМОГА! Ти сплатив внесок і вступив до гільдії.")
            print(f"У тебе залишилося {gold} монет.")
            return

    print(f"\nПРОГРАШ. Ти зібрав {gold} із потрібних {GUILD_FEE} монет.")
    print("Гільдія закрила набір. Цього разу ти залишаєшся учнем.")


if __name__ == "__main__":
    try:
        play()
    except (EOFError, KeyboardInterrupt):
        print("\nГру завершено.")