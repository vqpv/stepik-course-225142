bandits = ("Vitorio Zanzara", "Джек", "Dagdarion Dark", "Артур", "Алекс Глозман", "Рик", "Dark Horse")

coins = int(input())

if coins % len(bandits) == 0:
    print(f"Каждый бандит получит: {coins // len(bandits)} монет.")
else:
    print("Общая сумма добычи не делится поровну между бандитами.")
