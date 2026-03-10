# Q1 - create a function to determine whether a number is even or odd
#      by printing out a line saying "The entered number is odd"
#
#      It's ok that you Google if you don't know how to determine whether a
#      number is odd or even
#
def odd_or_even(x):
    # do something here
    if x%2 == 0:
        numIs = "even"
    else:
        numIs = "odd"
    print("The entered number is "+ numIs)



# Q2 - create a function to compare two integer. output the bigger number
#      Don't use the max() function for exercise purpose
def compare(x, y):
    if x>y:
        bigger = x
    elif x<y:
        bigger = y
    else:
        bigger = None
    print("The bigger number is {}".format(bigger))  # replace this line with the correct logic


# Q3 - create a function to compare three integer. output the bigger number
#      Don't use the max() function for exercise purpose
def compare_3(x, y, z):
    if x>y and x>z:
        biggest = x
    elif y>z and y>x:
        biggest = y
    elif z>y and z>x:
        biggest = z
    else:
        biggest = None
    print("The biggest number is {}".format(biggest))  # replace this line with the correct logic


# Q4 - create a function to compare 4 integer. output the bigger number
#      Don't use the max() function for exercise purpose
def compare_4(a, b, c, d):
    if a>b and a>c and a>d:
        biggest = a
    elif b>a and b>c and b>d:
        biggest = b
    elif c>a and c>b and c>d:
        biggest = c
    elif d>a and d>b and d>c:
        biggest = d
    else:
        biggest = None
    print("The bigger number is {}".format(biggest))  # replace this line with the correct logic


# Q5 - write a function to check whether a year is a leap year. return True or False
def leap_year(year):
    numString = str(year)
    diviString = numString[2:4]
    diviCheck = int(diviString)
    if diviCheck%4 == 0:
        isLeapYear = True
    else:
        isLeapYear = False
    return isLeapYear # replace this line with the correct logic


# Q6 - write a function to input 3 anglers of a triangle and check whether that is a
#      valid triangle. return True or False
def is_triangle(a, b, c):
    if (a+b+c)==180:
        isValid = True
    else:
        isValid = False
    # do something here
    return isValid  # replace this line with the correct logic

def test_sequence():
    inp1 = input("Enter an even or odd number: ")
    odd_or_even(int(inp1))
    
    inp1 = input("Enter first number: ")
    inp2 = input("Enter second number: ") 
    compare(int(inp1), int(inp2))
    
    inp1 = input("Enter first number: ")
    inp2 = input("Enter second number: ") 
    inp3 = input("Enter third number: ")
    compare_3(int(inp1), int(inp2), int(inp3))
    
    inp1 = input("Enter first number: ")
    inp2 = input("Enter second number: ") 
    inp3 = input("Enter third number: ")
    inp4 = input("Enter fourth number: ")
    compare_4(int(inp1), int(inp2), int(inp3), int(inp4))
    
    inp1 = input("Enter a year: ") 
    print(leap_year(int(inp1)))
    
    inp1 = input("Input angle 1 of 3: ")
    inp2 = input("Input angle 2 of 3: ") 
    inp3 = input("Input angle 3 of 3: ")
    print(is_triangle(int(inp1), int(inp2), int(inp3)))
    
test_sequence()
    
