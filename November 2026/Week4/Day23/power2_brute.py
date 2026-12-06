def func(n):
    if n==1:
        return True
    if n<=0 or n%2!=0:
        return False
    return func(n//2)