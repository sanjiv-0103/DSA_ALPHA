def search_range(nums,target):
    def bound(upper):
        lo=0
        hi=len(nums)
        while lo<hi:
            mid=lo+(hi-lo)//2
            if nums[mid]<target or (upper and nums[mid]==target):
                lo=mid+1
            else:
                hi=mid
        return lo
    first=bound(False)
    if first==len(nums) or nums[first]!=target:
        return [-1,-1]
    return [first,bound(True)-1]