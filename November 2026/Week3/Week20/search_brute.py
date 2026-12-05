def search(nums,target):
    first=last=-1
    for i in range(len(nums)):
        if nums[i]==target:
            if first==-1:
                first=i
            last=i
    return [first,last]