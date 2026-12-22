n = int(input())
start = int(input())
end = int(input())

numbers = (
    3, 1, 4, 1, 5, 9, 2, 6, 5, 3,
    5, 8, 9, 7, 9, 3, 2, 3, 8, 4,
    6, 2, 6, 4, 3, 3, 8, 3, 2, 7,
    9, 5, 0, 2, 8, 8, 4, 1, 9, 7,
    1, 6, 9, 3, 9, 9, 3, 7, 5, 1
)

try:
    i = numbers.index(n, start, end)
    print(f"Первое вхождение числа {n} в диапазоне от {start} до {end} находится на индексе: {i}")
except ValueError:
    print(f"Число {n} не найдено в диапазоне от {start} до {end}.")
