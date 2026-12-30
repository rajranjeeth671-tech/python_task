#Calculate the letter grade based on a numeric score. 
# A: 90-100, 
# B: 80-89, 
# C: 70-79, 
# D: 60-69, 
# F: below 60.

number = int(input("Enter a number: "))
if number >= 90:
    print("A")
elif number >= 80:
    print("B")
elif number >= 70:
    print("C")
elif number >= 60:
    print("D")
else:
    print("F")

