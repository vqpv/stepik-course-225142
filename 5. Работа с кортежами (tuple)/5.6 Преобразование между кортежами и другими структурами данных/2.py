message_tuple = ('Агент', 'Джей,', 'твоя', 'следующая', 'миссия')

word = input()

new_message_tuple = message_tuple + (word, )

print(f"Исходное сообщение: {message_tuple}")
print(f"Полное сообщение: {" ".join(new_message_tuple)}")
