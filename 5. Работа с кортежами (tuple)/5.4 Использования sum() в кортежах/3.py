stones = tuple((i.split()[0], int(i.split()[1])) for i in input().split(", "))

lst = []
for stone_type, _ in stones:
    if stone_type not in lst:
        lst.append(stone_type)

for stone_type in lst:
    result = sum(power for t, power in stones if t == stone_type)
    print(f"Общая сила {stone_type} камень: {result}")
