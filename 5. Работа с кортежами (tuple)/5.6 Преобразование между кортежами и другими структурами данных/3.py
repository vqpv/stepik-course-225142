old_passwords = ('virus', 'antivirus', 'zombie', 'virus', 'bio', 'zombie', 'bio', 'virus', 'biohazard', 'virus', 'biohazard')

password_1 = input()
password_2 = input()

lst_old_passwords = list(old_passwords)

lst_old_passwords.extend([password_1, password_2])

passwords = []

for i in lst_old_passwords:
    if i not in passwords:
        passwords.append(i)

passwords.sort(key=len)
new_passwords = tuple(passwords)

print(f"Старый кортеж паролей: {old_passwords}")
print(f"Новый кортеж паролей: {new_passwords}")
