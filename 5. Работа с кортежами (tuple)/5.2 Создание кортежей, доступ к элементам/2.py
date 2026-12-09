employees = (("Иван", 30, "менеджер"), ("Алексей", 25, "разработчик"), ("Мария", 35, "директор"))

name = input()
result = ""

for e in employees:
    if e[0] == name:
        result = f"Возраст: {e[1]}, Должность: {e[2]}"
        break

if result:
    print(result)
else:
    print("Сотрудник не найден.")
