# Write a program to swap two numbers 

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
temp = num1
num1 = num2
num2 = temp

print("After swapping: ",num1,num2)

# Another approach
num1,num2 = num2,num1
print("After swapping: ",num1,num2)

# Another approach
num1 = num1+num2 
num2 = num1-num2 
num1 = num1-num2
print("After swapping: ",num1,num2)
