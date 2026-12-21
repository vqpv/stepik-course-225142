n = int(input())

result = ()
a_1 = a_2 = a_3 = 1

for i in range(1, n + 1):
    if i >= 4:
        next_a = a_1 + a_2 + a_3
        a_1, a_2, a_3 = a_2, a_3, next_a
        result += (next_a, )
    else:
        result += (1, )

print(*result)
