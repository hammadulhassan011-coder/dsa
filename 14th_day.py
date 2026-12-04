# Bubble sort 
l=[3,7,2,5,4]
n=len(l)
for i in range(n):
    swapped=False
    for j in range(0,n-1-i):
        if l[j]>l[j+1]:
            l[j],l[j+1]=l[j+1],l[j]
            swapped=True
            if not swapped:
                break
print(l)