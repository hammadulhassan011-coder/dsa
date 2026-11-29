#Recursion Concept
def greet(count=0):
  
    if count==4:
        return
    print("Hello user")
    
    greet(count+1)


greet()