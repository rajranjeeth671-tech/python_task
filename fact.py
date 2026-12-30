# n = int(input("Enter a number: "))
# factorial = 1
# for i in range(1, n + 1):
#     factorial *= i
# print("The factorial of", n, "is", factorial)

# Factorial: n = 5
# 5 x 4 x 3 x 2 x 1

n=10
factorial = 1

for i in range (n,0,-1):
	factorial *=i

print (factorial)