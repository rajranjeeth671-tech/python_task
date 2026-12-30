#1 print Hello, World!
print("Hello, World!")

#2 Greet user 'Hello, [name]!'
input_name = input("Enter your name: ")
print("Hello, " + input_name + "!")

#3 Print multiplication table of a number
input_number = input("Enter a number: ")
for i in range(1, 11):
    print(input_number + " X " + str(i) + " = " + str(int(input_number) * i))

#4 Print quotient and remainder of two numbers
num1 = input("Enter the first number: ")
num2 = input("Enter the second number: ")
quotient, reminder = divmod(int(num1), int(num2))
print("quotient: " + str(int(num1) // int(num2)))
print("remainder: " + str(int(num1) % int(num2)))
print("Divmod: quotient = " + str(quotient) + ", remainder = " + str(reminder) )