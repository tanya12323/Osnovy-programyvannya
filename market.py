from data import RECIPES
from inventory import remove_item
from menu import choose_item, read_number


def sell_potions(potions, name, quantity):
    price = RECIPES[name]["price"]
    remove_item(potions, name, quantity)
    return price * quantity


def evening_market(potions, gold):
    print("\nВЕЧІР. Відкрився ринок.")
    if not potions:
        print("У тебе немає зіль для продажу.")

    while potions:
        names = list(potions)
        options = [
            f"{name} × {potions[name]} — {RECIPES[name]['price']} монет за штуку"
            for name in names
        ]
        print(f"\nМонет: {gold}")
        index = choose_item(options, "Що продати? ", "Закрити ринок")
        if index is None:
            break

        name = names[index]
        quantity = read_number("Скільки зіль продати? ", 1, potions[name])

        try:
            earned = sell_potions(potions, name, quantity)
        except ValueError as error:
            print(error)
        else:
            gold += earned
            print(f"Отримано {earned} монет. Усього: {gold}.")

    return gold