def countsq(n):
    lo=1
    hi=n
    ans=0
    while lo<=hi:
        mid=lo+(hi-lo)//2
        if mid*mid<n:
            ans=mid
            lo=mid+1
        else:
            hi=mid-1
    return ans