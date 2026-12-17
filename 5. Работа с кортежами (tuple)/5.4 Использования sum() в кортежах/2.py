nums = tuple(map(int, input().split()))

result = sum(i for i in nums if i > 0) + sum(i for i in nums if i < 0) * 2

if result < 10:
    result *= 2

print("Сила камней:", result)
