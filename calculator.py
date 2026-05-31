# calculation for 2 digits :

# addition
def sum(a,b):
    return a + b

# subtraction
def sub(a,b):
    return a - b

# multiplication
def mul(a,b):
    return a * b

# division
def div(a,b):
    return a / b

# average
def avg(a,b):
    return (a + b) / 2
 
#  user input
print("operation this calculator can do:\n"\
       "1. addition \n"\
       "2. subtraction \n"\
       "3. multiplacation\n"\
       "4. division\n"\
       "5. average")        
select = int(input("please select an option: "))
num1 = int(input("first number: "))
num2 = int(input("second number: "))

# print result
if select == 1:
    print(num1 ,"+",num2,"=",sum(num1,num2))

elif select == 2:
    print(num1 ,"-",num2,"=",sub(num1,num2))

elif select == 3:
    print(num1,"x",num2,"=",mul(num1,num2))

elif select == 4:
    print(num1,"/",num2,"=",(div(num1,num2)))

elif select == 5:
    print(num1,"~",num2,"=",avg(num1,num2))

else :
    print("invalid operation")