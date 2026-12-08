N = int(input())

t = ()
new_t = ()

for _ in range(N):
    t += (int(input()),)

new_t = (t[-1],) + t[:-1] if N > 0 else t

print("Исходный кортеж:", t)
print("Кортеж после сдвига:", new_t)
