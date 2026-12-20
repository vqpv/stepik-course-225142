nums = tuple(map(int, input().split()))
n = int(input())

k = nums.count(n)

print(f"Число {n} встречается {k} раз(а) в кортеже.")
print(f"Первое вхождение числа {n} находится на индексе {nums.index(n)}." if k >= 1 else f"Число {n} не найдено в кортеже.")
