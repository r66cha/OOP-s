nums = [1, 2, 3, 0, 0, 4, 0, 5]
current = 0
len_nums = len(nums)
while current < len_nums:
    if nums[current] == 0:
        nums.pop(current)
        nums.append(0)
        len_nums -= 1
    else:
        current += 1

print(nums)
