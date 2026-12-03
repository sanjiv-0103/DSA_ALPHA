def search(nums,target,i=0):
    if i==len(nums):
        return -1
    if nums[i]==target:
        return i
    return search(nums,target,i+1)