from data import RECIPES
from inventory import POTION_SLOTS, POTION_STACK, add_item, remove_item
from menu import choose_item


def recipe_ingredients(recipe, ingredients):
    selected = []
    for first, second in recipe["pairs"]:
        if ingredients.get(first, 0) > 0:
            selected.append(first)
        elif ingredients.get(second, 0) > 0:
            selected.append(second)
        else:
            return None
    return selected


def brew(name, ingredients, potions):
    needed = recipe_ingredients(RECIPES[name], ingredients)
    if needed is None:
        raise ValueError("Для цього зілля бракує інгредієнтів.")

    add_item(potions, name, 1, POTION_SLOTS, POTION_STACK)
    for item in needed:
        remove_item(ingredients, item, 1)

    return needed


def show_recipe_book(ingredients):
    print("\nКНИГА РЕЦЕПТІВ")
    print("Для кожного зілля потрібен один інгредієнт із кожної пари.")

    for name, recipe in RECIPES.items():
        first_pair, second_pair = recipe["pairs"]
        print(f"\n{name} — {recipe['price']} монет")

        if recipe_ingredients(recipe, ingredients) is not None:
            print("  Можна зварити.")

        print(f"  1. {first_pair[0]} або {first_pair[1]}")
        print(f"  2. {second_pair[0]} або {second_pair[1]}")


def brew_menu(ingredients, potions):
    available = []
    for name, recipe in RECIPES.items():
        if recipe_ingredients(recipe, ingredients) is not None:
            available.append(name)

    if not available:
        print("Поки бракує інгредієнтів для варіння.")
        return

    options = [f"{name} — {RECIPES[name]['price']} монет" for name in available]
    index = choose_item(options, "Що зварити? ")
    if index is None:
        return

    name = available[index]
    try:
        used = brew(name, ingredients, potions)
    except ValueError as error:
        print(error)
    else:
        print(f"Зварено «{name}». Витрачено: {', '.join(used)}.")