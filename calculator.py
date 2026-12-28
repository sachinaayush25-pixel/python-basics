
#import pandas

#df = pandas.read_csv("/Users/aayushmane/Downloads/ind_nifty50list.csv")
# print(df)

# program for calculator

number1 = float(input("Enter first number: "))
number2 = float(input("Enter second number: "))

print("Select operation:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = input("Enter choice (1/2/3/4): ")

if int(choice) == 1:
    result = number1 + number2
    print("The result of addition is: ", result)
elif int(choice) == 2:
    result = number1 - number2
    print("The result of subtraction is: ", result)
elif int(choice) == 3:
    result = number1 * number2
    print("The result of multiplication is: ", result)
elif int(choice) == 4:
    if number2 != 0:
        result = number1 / number2
        print("The result of division is: ", result)
    else:
        print("Error: Division by zero is not allowed.")



