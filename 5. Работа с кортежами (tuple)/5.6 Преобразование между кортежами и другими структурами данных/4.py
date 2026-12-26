old_books = (
    'Мастер и Маргарита',
    'Война и мир',
    '1984',
    'Преступление и наказание',
    '451 градус по Фаренгейту',
    '1984'
)

new_books = input().split(", ")

print(f"Исходный кортеж книг: {old_books}")

all_books = list(old_books) + new_books

unique_books = []

for book in all_books:
    if book not in unique_books:
        unique_books.append(book)

unique_books.sort()

print(f"Новый кортеж книг: {tuple(unique_books)}")
