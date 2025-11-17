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
    name = input("Введіть назву товару: ")
    quantity = int(input("Введіть кількість: "))
    price = float(input("Введіть ціну за одиницю: "))

    item = {
        "name": name,
        "quantity": quantity,
        "price": price
    }
    shopping_list.append(item)
    
    print(f"✅ {name} додано до списку!")

#---------------------

def show_list(shopping_list):
    if not shopping_list:
        print("\nList is empty")
        return
    
    print("\nYour list: ")
    for i, item in enumerate(shopping_list, start=1):
        print(f"{i}. {item['name']} — {item['quantity']} x {item['price']}€")


# ----------------------------

def count_total(shopping_list):
    total = 0
    for item in shopping_list:
        total += item["quantity"] * item["price"]
    print(f"Total price: {total:.2f}€")


def save_to_file(shopping_list):
    with open("text.txt", "w", encoding="utf-8") as f:     # "w" -  стирає файл
        for i, item in enumerate(shopping_list, start=1):
            f.write(f"{i}. {item['name']} {item['quantity']} {item['price']}\n")

    print("Файл збережено!")


def load_from_file():
    shopping_list = []

    try:
        with open("text.txt", "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split()

                if len(parts) < 4:
                    continue

                name = parts[1]
                quantity = int(parts[2])
                price = float(parts[3])

                item = {
                    "name": name,
                    "quantity": quantity,
                    "price": price
                }
                shopping_list.append(item)

        print("✅ Load file")

    except FileNotFoundError:
        print("Файл не знайдено!")
        return []

    return shopping_list



def main():
    print("Вітаю у менеджері покупок!")

    shopping_list = []
      
    while True:
        print('''
Меню:
1. Додати покупку
2. Переглянути список
3. Порахувати загальну суму
4. Зберегти у файл
5. Завантажити з файлу
6. Вихід
          ''')
        try:
            choice = int(input("Ваш вибір: "))
        except ValueError:
            print("Помилка! Введіть число від 1 до 6.")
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
                shopping_list = load_from_file()

            case 6:
                print("До побачення!")
                break

            case _:
                print("Помилка! Введіть число від 1 до 6.")


if __name__ == "__main__":
    main()

# ----------------------------------------------------

# def show_list(shopping_list):
#     # shopping_list = [
#     #     {"name": "Хліб", "quantity": 2,  "price": 25},
#     #     {"name": "Хліб2", "quantity": 2,  "price": 25}
#     #     ]
#     # for i in range(len(shopping_list)):
#     #     print(f"{i+1}. {shopping_list[i]["name"]} - {shopping_list[i]["quantity"]} x {shopping_list[i]["price"]}€")
        
#     for i, item in enumerate(shopping_list, start=1):
#         # print(i, item)
#         print(f"{i}. {item["name"]} - {item["quantity"]} x {item["price"]}€")