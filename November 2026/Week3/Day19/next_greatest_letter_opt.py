def nextgreatest(letters,target):
    lo=0
    hi=len(letters)-1
    while lo<=hi:
        mid=lo+(hi-lo)//2
        if letters[mid]<=target:
            lo=mid+1
        else:
            hi=mid-1
    return letters[lo%len(letters)]