s = input().split()

t_s = tuple(s)

c = t_s.count("☀️")

unique_index = -1

for i, j in enumerate(t_s):
    if t_s.count(j) == 1:
        unique_index = i
        break

print((c, unique_index))
