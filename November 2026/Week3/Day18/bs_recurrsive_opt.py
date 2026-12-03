def search(nums,target):
    def solve(lo,hi):
        if lo>hi:
            return -1
        mid=lo+(hi-lo)//2
        if nums[mid]==target:
            return mid
        if nums[mid]<target:
            return solve(mid+1,hi)
        return solve(lo,mid-1)
    return solve(0,len(nums)-1)