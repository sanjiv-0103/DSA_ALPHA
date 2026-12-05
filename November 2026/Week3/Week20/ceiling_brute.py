def ceiling(nums,target):
    for num in nums:
        if num>=target:
            return num
    return -1