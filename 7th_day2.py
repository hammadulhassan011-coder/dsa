# Tail Recursion 
def greet(count=0):
    if count==4:
        return
    greet(count+1)
    print("Hello Hammad ")

greet()
