def func(n):
    lo=1
    hi=n+1
    while lo<hi:
        mid=lo+(hi-lo)//2
        if isBadVersion(mid):
            hi=mid
        else:
            lo=mid+1
    return lo-1