letters = tuple(input().split())

l_letters = list(letters)

unique_letters = []

for i in l_letters:
    if i not in unique_letters:
        unique_letters.append(i)

c = len(l_letters) - len(unique_letters)

unique_letters.sort()
t_unique_letters = tuple(unique_letters)

print(t_unique_letters)
print(c)
