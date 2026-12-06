def perfect_square(num):
    lo=1
    hi=num
    while lo<=hi:
        mid=lo+(hi-lo)//2
        if mid*mid==num:
            return True
        elif mid*mid<num:
            lo=mid+1
        else:
            hi=mid-1
    return False