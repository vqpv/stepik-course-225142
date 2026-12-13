s = input()

t = []
i = 0

while i < len(s):
    if s[i] == '(':
        j = s.index(')', i)
        inner = s[i+1:j]
        a, b = inner.split(',')
        t.append((int(a), int(b)))
        i = j + 1
    else:
        i += 1

firsts = [t[0] for t in t]

min_t = t[firsts.index(min(firsts))]
max_t = t[firsts.index(max(firsts))]

print(f"Кортеж с минимальным первым элементом: {min_t}")
print(f"Кортеж с максимальным первым элементом: {max_t}")
