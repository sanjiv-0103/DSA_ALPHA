def BadVersion(n):
    lo=1
    hi=n
    while lo<hi:
        mid=lo+(hi-lo)//2
        if isBadVersion(mid): #this is a built in function which will return True if the version is bad and False if the version is good
            hi=mid
        else:
            lo=mid+1
    return lo