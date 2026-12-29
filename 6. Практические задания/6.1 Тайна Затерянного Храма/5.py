nums = map(int, input().split(","))

t_nums = tuple(nums)
summa = sum(t_nums)

new_t_nums = ()

for i in t_nums:
    new_t_nums += (summa - i, )

print(summa)
print(new_t_nums)
