# Functional Recursion

def fun(n):
    if n==1:
        print()
        return 1   
    return n+fun(n-1)
print(fun(10))
    