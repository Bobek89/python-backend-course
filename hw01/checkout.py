
items = []

while True:
    line = input("Введите товар (название цена количество): ")

    if line == "":
        break

    parts = line.split()

    if len(parts) != 3:
        print("Ошибка: нужно ввести 3 части: название, цена, количество.")
        continue

    name = parts[0]

    try:
        price = float(parts[1])
        quantity = int(parts[2])
    except ValueError:
        print("Ошибка: цена должна быть числом, количество должно быть целым числом.")
        continue

    if price < 0:
        print("Ошибка: цена не может быть отрицательной.")
        continue

    if quantity <= 0:
        print("Ошибка: количество должно быть больше 0.")
        continue

    items.append({
        "name": name,
        "price": price,
        "quantity": quantity
    })

print("\n" + "=" * 50)
print("                    ЧЕК")
print("=" * 50)

total = 0

for item in items:
    amount = item["price"] * item["quantity"]
    total += amount

    print(
        f'{item["name"]:<15} '
        f'{item["quantity"]:>3} x '
        f'{item["price"]:>8.2f} = '
        f'{amount:>10.2f}'
    )

print("-" * 50)
print(f'{"Итого:":<35}{total:>10.2f}')

if total >= 30000:
    discount_rate = 0.10
elif total >= 10000:
    discount_rate = 0.05
else:
    discount_rate = 0

discount = total * discount_rate
payment = total - discount

print(f'{"Скидка:":<35}{discount:>10.2f}')
print(f'{"К оплате:":<35}{payment:>10.2f}')
print("=" * 50)
