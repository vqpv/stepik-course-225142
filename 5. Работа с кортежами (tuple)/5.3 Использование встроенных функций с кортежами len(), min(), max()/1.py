fruits = tuple(input().split())

first = fruits[0]
last = fruits[0]

for fruit in fruits:
    if fruit < first:
        first = fruit
    if fruit > last:
        last = fruit

print(f"Количество фруктов в списке: {len(fruits)}")
print(f"Фрукт, который идет первым по алфавиту: {first}")
print(f"Фрукт, который идет последним по алфавиту: {last}")
