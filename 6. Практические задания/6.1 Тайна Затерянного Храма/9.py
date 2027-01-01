s_1 = tuple(input().split())
s_2 = tuple(input().split())

t = s_1 + s_2

unique_s = []

for i in t:
    if i not in unique_s:
        unique_s.append(i)

if len(unique_s) % 2 == 0:
    unique_s.sort()
else:
    unique_s = unique_s[::-1]

print(tuple(unique_s))
