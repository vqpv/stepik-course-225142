nums = map(int, input().split())

t_nums = tuple(nums)
min_num = min(t_nums)
max_num = max(t_nums)

new_t_nums = ()

for i in t_nums:
    if i != min_num and i != max_num:
        new_t_nums += (i, )

print(min_num, max_num)
print(new_t_nums)
