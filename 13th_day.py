# Fibonacci Number 
class Solution:
    def fun(self,n)->int:
        if n<=1:
            return n
        return self.fun(n-1)+self.fun(n-2)
    
n=4
result=Solution()
print(result.fun(n))