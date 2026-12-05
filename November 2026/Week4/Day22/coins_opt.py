def arrange_coins(n):
    lo=0
    hi=n
    ans=0
    while lo<=hi:
        mid=lo+(hi-lo)//2
        coins=mid*(mid+1)//2
        if coins<=n:
            ans=mid
            lo=mid+1
        else:
            hi=mid-1
    return ans