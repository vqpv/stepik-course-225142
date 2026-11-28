s = input()

temps = list(map(int, s.split()))


def find(mn, mx):
    return mn * mx

print(find(min(temps), max(temps)))
print(temps)
