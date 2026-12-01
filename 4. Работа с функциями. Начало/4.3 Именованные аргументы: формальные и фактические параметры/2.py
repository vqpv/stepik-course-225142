def calculate_platform(length, width, mode=0):
    if mode == 0:
        return 2 * (length + width)
    else:
        return length * width
