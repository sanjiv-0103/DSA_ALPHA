def floor_ceil(nums, x):
    floor = None
    ceil = None
    for num in nums:
        if num<=x:
            floor=num
        if num>=x:
            ceil=num
            break
    return [floor,ceil]