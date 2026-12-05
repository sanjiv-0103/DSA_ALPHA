def search(matrix,target):
    m=len(matrix)
    n=len(matrix[0])
    lo=0
    hi=m*n-1
    while lo<=hi:
        mid=lo+(hi-lo)//2
        num=matrix[mid//n][mid%n]
        if num==target:
            return True
        elif num<target:
            lo=mid+1
        else:
            hi=mid-1
    return False