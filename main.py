# Проект: “Менеджер покупок”

# Створіть невелику консольну програму, яка допоможе користувачеві планувати покупки, рахувати суму, зберігати дані у файлі та завантажувати їх при повторному запуску. Money-mebeger Вітаю у менеджері покупок! Меню:

# Додати покупку
# Переглянути список
# Порахувати загальну суму
# Зберегти файл
# Завантажити з файлу
# Вихід Вашого вибору: 
# 1 Введіть назву товару: Хліб 
# Введіть кількість: 2 
# Введіть ціну за одиницю: 25 
# ✅ Хліб додано до списку

def add_item(shopping_list):
    # Додаю нову покупку до поточного списку
    name = input("Назва товару: ").strip()

    try:
        # Кількість і ціна зберігаються як числа для подальших обчислень
        quantity = int(input("Кількість: "))
        price = float(input("Ціна за одиницю: "))
    except ValueError:
        print("❌ Помилка. Кількість і ціна мають бути числами.")
        return

    # Кожна покупка описується словником
    item = {
        "name": name,
        "quantity": quantity,
        "price": price
    }

    shopping_list.append(item)
    print(f"✅ {name} додано до списку!")


def show_list(shopping_list):
    # Перевіряю, чи є що показувати
    if not shopping_list:
        print("Список порожній.")
        return

    print("\nМій список покупок:")
    for i, item in enumerate(shopping_list, start=1):
        # Нумерація робить список зручнішим для перегляду
        print(f"{i}. {item['name']} — {item['quantity']} x {item['price']}€")


def count_total(shopping_list):
    # Підрахунок загальної суми всіх покупок
    total = 0
    for item in shopping_list:
        total += item["quantity"] * item["price"]

    print(f"Загальна сума: {total:.2f}€")


def save_to_file(shopping_list):
    # Зберігаю дані у файл, щоб їх можна було використати пізніше
    with open("text.txt", "w", encoding="utf-8") as file:
        for item in shopping_list:
            # Формат з роздільником ';' спрощує подальше зчитування
            file.write(f"{item['name']};{item['quantity']};{item['price']}\n")

    print("Файл збережено.")


def load_from_file():
    # Завантажую збережені покупки з файлу
    shopping_list = []

    try:
        with open("text.txt", "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split(";")

                # Пропускаю рядки з некоректною структурою
                if len(parts) != 3:
                    continue

                item = {
                    "name": parts[0],
                    "quantity": int(parts[1]),
                    "price": float(parts[2])
                }

                shopping_list.append(item)

        print("✅ Дані завантажено.")

    except FileNotFoundError:
        # Якщо файл ще не створений, починаю з порожнього списку
        print("Файл не знайдено. Працюю з порожнім списком.")

    return shopping_list


def main():
    # Точка запуску програми та головний цикл
    print("Вітаю у менеджері покупок!")

    shopping_list = []

    while True:
        print("""
Меню:
1. Додати покупку
2. Переглянути список
3. Порахувати загальну суму
4. Зберегти у файл
5. Завантажити з файлу
6. Вихід
""")

        try:
            choice = int(input("Мій вибір: "))
        except ValueError:
            print("❌ Потрібно ввести число від 1 до 6.")
            continue

        match choice:
            case 1:
                add_item(shopping_list)
            case 2:
                show_list(shopping_list)
            case 3:
                count_total(shopping_list)
            case 4:
                save_to_file(shopping_list)
            case 5:
                # При завантаженні оновлюю поточний список
                shopping_list = load_from_file()
            case 6:
                print("Роботу завершено. До побачення!")
                break
            case _:
                print("❌ Потрібно ввести число від 1 до 6.")


if __name__ == "__main__":
    main()