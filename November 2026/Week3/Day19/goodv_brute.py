def func(n):
    for i in range(1,n+1):
        if isBadVersion(i):
            return i-1
    return n