# check the type of variable assinged using input function and also try to interchange the class type
a = input("Enter your name : ") 
print(type(a))
b = int(input("Enter your marks of class 12 : ")) # converted string into integer
print(type(b))
c = float(input("Enter your height : ")) # converted string into float
print(type(c))
d = input("Enter number 1 : ")
e = input("Enter number 2 : ")
output = (d <= e)
print(output)
print(type(output))
# string cannot converted into integer and float like in f and g variable by using sting inside input
# f = int(input("Enter your name :"))
# print(type(f))
# g = float(input("Enter your name :"))
# print(type(g))