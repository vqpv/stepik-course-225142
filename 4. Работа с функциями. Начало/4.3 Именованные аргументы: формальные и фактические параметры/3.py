def register(name, position="Студент", city="Неизвестен"):
    if not position or not position.strip():
        position="Студент"
    if not city or not city.strip():
        city="Неизвестен"
    print(f"Участник {name} зарегистрирован как {position} из города {city}.")
