# Array Reverse using Recursion
num=[1,2,5,4]
result=[]
index=len(num)-1
def func(num,index):

    if index<0:
        return
    result.append(num[index])
    func(num,index-1)
func(num,index)
print(result)