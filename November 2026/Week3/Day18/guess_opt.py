def guessnum(n):
    lo=1
    hi=n
    while lo<=hi:
        mid=lo+(hi-lo)//2
        res=guess(mid)
        if res==0:
            return mid
        elif res<0:
            hi=mid-1
        else:
            lo=mid+1