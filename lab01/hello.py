
from datetime import date

name = input("Введите ваше имя: ")
birth_year = int(input("Введите год рождения: "))

current_year = date.today().year
age = current_year - birth_year

print(f"Привет, {name}!")
print(f"В конце {current_year} года вам будет {age} лет.")
