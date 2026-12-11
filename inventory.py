INGREDIENT_SLOTS = 25
INGREDIENT_STACK = 25
POTION_SLOTS = 10
POTION_STACK = 10


def slots_used(items, stack_size):
    total = 0
    for quantity in items.values():
        total += (quantity + stack_size - 1) // stack_size
    return total


def add_item(items, name, quantity, slot_limit, stack_size):
    if quantity <= 0:
        raise ValueError("Кількість має бути більшою за нуль.")

    new_items = items.copy()
    new_items[name] = new_items.get(name, 0) + quantity

    if slots_used(new_items, stack_size) > slot_limit:
        raise ValueError("В інвентарі немає місця.")

    items[name] = new_items[name]


def remove_item(items, name, quantity):
    if quantity <= 0:
        raise ValueError("Кількість має бути більшою за нуль.")

    remaining = items.get(name, 0) - quantity
    if remaining < 0:
        raise ValueError(f"Не вистачає предмета «{name}».")

    if remaining == 0:
        del items[name]
    else:
        items[name] = remaining


def show_inventory(title, items, slot_limit, stack_size):
    print(f"\n{title} ({slots_used(items, stack_size)}/{slot_limit} слотів)")
    if not items:
        print("Порожньо.")

    for name, quantity in items.items():
        print(f"  {name} × {quantity}")