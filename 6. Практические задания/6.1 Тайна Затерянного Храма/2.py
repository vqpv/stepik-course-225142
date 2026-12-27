n_1 = int(input())
n_2 = int(input())
n_3 = int(input())

t = (n_1, n_2, n_3)
l = list(t)
l.sort()
new_t = tuple(l)

print(new_t[1])
