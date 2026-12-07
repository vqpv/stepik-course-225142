N = int(input())

max_d = -1
mad_p = None

for _ in range(N):
    x = float(input())
    y = float(input())
    p = (x, y)
    d = round((x * x + y * y) ** 0.5, 2)
    if d > max_d:
        max_d = d
        max_p = p

print(max_p)
print(f"{max_d:.2f}")
