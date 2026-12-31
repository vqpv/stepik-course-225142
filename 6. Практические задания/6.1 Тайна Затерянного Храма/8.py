s = tuple(input().split())

l_s = len(s)

if l_s < 3:
    print("Ошибка! Недостаточно символов!")
elif 3 <= l_s <= 6:
    print(s[-3:])
elif l_s > 6:
    print(s[:3] + s[-3:])
