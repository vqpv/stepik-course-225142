words = input().split()

t_words = tuple(words)

unique_words = []

for i in t_words:
    if i not in unique_words:
        unique_words.append(i)

print(len(unique_words))
print(t_words)
