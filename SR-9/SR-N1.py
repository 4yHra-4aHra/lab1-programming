# Инвентарь — словарь {товар: количество}
inventory = {}

def add_item(name, count):
    """Добавить товар (или увеличить количество, если уже есть)."""
    if count <= 0:
        print("Количество должно быть положительным.")
        return
    inventory[name] = inventory.get(name, 0) + count
    print(f"Добавлено: {name} x{count}")

def remove_item(name):
    """Удалить товар из инвентаря."""
    if name in inventory:
        del inventory[name]
        print(f"Удалено: {name}")
    else:
        print(f"Товара '{name}' нет в инвентаре.")

def update_item(name, count):
    """Обновить количество товара."""
    if name not in inventory:
        print(f"Товара '{name}' нет в инвентаре.")
        return
    if count < 0:
        print("Количество не может быть отрицательным.")
        return
    inventory[name] = count
    print(f"Обновлено: {name} -> {count}")

def show_inventory():
    """Показать весь инвентарь."""
    if not inventory:
        print("Инвентарь пуст.")
        return
    print("\n--- Инвентарь ---")
    for name, count in inventory.items():
        print(f"{name}: {count}")
    print("-----------------\n")

# Пример работы
add_item("Яблоки", 10)
add_item("Бананы", 5)
add_item("Яблоки", 3)
show_inventory()

update_item("Бананы", 8)
remove_item("Яблоки")
update_item("Пистолет", 1)
add_item("Пистолет", 1)
add_item("Патроны", 5)
show_inventory()
update_item("Патроны", 10)
show_inventory()
