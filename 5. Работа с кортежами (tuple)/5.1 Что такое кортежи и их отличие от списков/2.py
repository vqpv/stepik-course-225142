s_1 = input()
s_2 = input()

result = (tuple(s_1.split()) + tuple(s_2.split())) * 2

print(f"Список вещей на экспедицию: {result}")
