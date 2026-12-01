num=[2,1,4,9,6,3,4,0,5]
l=3
r=7
def func(num,l,r):
    if l>=r:
        return
    num[l],num[r]=num[r],num[l]
    func(num,l+1,r-1)
func(num,l,r)
print(num)