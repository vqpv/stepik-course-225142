N = int(input())

characters = []
for _ in range(N):
    n, r = input().strip().split(", ")
    c = (n.strip(), r.strip())
    characters.append(c)

t = tuple(c for c in characters if c[1] == "Главная роль")

if t:
    print("Персонажи, играющие главную роль:")
    for c in t:
        print(c)
else:
    print("Персонажи отсутствуют")
