cities = ('Эльдорадо', 'Люминор', 'Арканум')
populations = (5000, 7000, 12000)
magics = ('Земная магия', 'Воздушная магия', 'Водная магия')

city_n = input()
population_n = int(input())
magic_n = input()

cities += (city_n,)
populations += (population_n,)
magics += (magic_n,)

print(cities)
print(populations)
print(magics)
