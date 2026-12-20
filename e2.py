x = 10 
def show(): 
    x = 5 
    print("inside:", x) # x = 5 is local
show() 
print("outside:", x) # x = 10 is global