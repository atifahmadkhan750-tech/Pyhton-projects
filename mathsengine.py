print("WELCOME TO THIS MATHSENGINE")

# user input

print("funtions this engine can perform:-")
print("1. Table generator")
print("2. Find LCM & HCF")
print("3. Prime checker")

select = int(input("select function: "))

# table generator

if select == 1:
    number = int(input("enter number: "))
    for i in range(1,11):
        print(number,"x",i,"=",number*i)

elif select == 2:
    num1 = int(input("first number: "))
    num2 = int(input("second number: "))
    import math
    print("HCF = ",math.gcd(num1,num2))
    print("LCM = ",math.lcm(num1,num2))

elif select == 3:
    a = int(input("enter number: "))
    
    


    

