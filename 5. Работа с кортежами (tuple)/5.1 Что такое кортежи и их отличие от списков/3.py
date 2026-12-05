N = int(input())

t = ()

for _ in range(N):
    t += (int(input()),)

m = sum(t) / len(t)

t_2 = tuple(i for i in t if i >= m)

print(t)
print(format(m, ".2f"))
print(t_2)
