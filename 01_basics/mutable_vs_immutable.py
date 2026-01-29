x = 10
y = x
x = 15
print(x) # Here we are changing the refernce of x but the previous value will still be stored in memory 
print(y) # Here y is referencing older x's value in memory , it is still there in memory 

name = "Harshit"
print(name)
name = "HarshitMishra"
print(name)