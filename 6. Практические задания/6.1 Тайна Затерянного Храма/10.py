s = tuple(input().split())

new_s = []

for i in s:
    if i.isalpha():
        new_s.append(i)

result = "".join(new_s)

print(result)
print("Ключевая буква:", result[len(result) // 2])
