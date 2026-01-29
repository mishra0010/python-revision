x = 10
y = x
x = 15
print(x) # Here we are changing the refernce of x but the previous value will still be stored in memory 
print(y) # Here y is referencing older x's value in memory , it is still there in memory 

name = "Harshit" # Here harshit is a string in memory refrenced by name.
print(name)
name = "HarshitMishra" # We are changing refrence of name to string"HarshitMishra" but "Harshit" is still there in memory (Immutable)
print(name)