#Palindrome Number
num = 1232123
rev = ""


if num >=0:
	for i in str(num)[::-1]:
		rev = rev + i
	if num == int(rev):
		print ("true")
	else:
		print ("false")
else:
	print ("false")