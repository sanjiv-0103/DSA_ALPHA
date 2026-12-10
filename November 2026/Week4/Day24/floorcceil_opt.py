def floor_ceil(nums,x):
    lo=0
    hi=len(nums)-1
    floor=ceil=None
    while lo<=hi:
        mid=lo+(hi-lo)//2
        if nums[mid]==x:
            return [x,x]
        elif nums[mid]<x:
            floor=nums[mid]
            lo=mid+1
        else:
            ceil=nums[mid]
            hi=mid-1
    return [floor,ceil]