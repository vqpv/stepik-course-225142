N = int(input())

max_b = -1
mad_c = None

for _ in range(N):
    R = int(input())
    G = int(input())
    B = int(input())
    color = (R, G, B)
    brightness = R + G + B
    if brightness > max_b:
        max_b = brightness
        max_c = color

print(max_c)
print(max_b)
