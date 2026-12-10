ingredient1 = ("Перо феникса", 5, "Очень редкий", "Воскрешение")
ingredient2 = ("Лунный камень", 3, "Редкий", "Усиление магии")
ingredient3 = ("Черный песок", 2, "Обычный", "Защита от огня")

index = int(input())

if index == 0:
    i = ingredient1
elif index == 1:
    i = ingredient2
elif index == 2:
    i = ingredient3

print(f"Название: {i[0]}")
print(f"Сила: {i[1]}")
print(f"Редкость: {i[2]}")
print(f"Эффект: {i[3]}")
