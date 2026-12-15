horses = (("Буря", 48), ("Черный ворон", 44), ("Молния", 60))

name = input()
d = int(input())

s = None

for i, j in horses:
    if i == name:
        s = j
        break
if s:
    h = d / s
    m = round((h - int(h)) * 60)
    print(f"Лошадь {name} пройдет {d} км за {int(h)} часов и {m} минут.")
else:
    print("Лошадь с таким именем не найдена.")
