old_passwords = ('qwerty', '123456', 'abc123')

password = input()

lst_old_passwords = list(old_passwords)

lst_old_passwords.append(password)

new_passwords = tuple(lst_old_passwords)

print(f"Старый кортеж: {old_passwords}")
print(f"Новый кортеж: {new_passwords}")
