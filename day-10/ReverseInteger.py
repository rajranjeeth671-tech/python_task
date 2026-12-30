#Reverse Integer

inte = -1123
rev = ""
negetiveflag = False

if inte < 0:
	inte = inte * -1
	negetiveflag = True

for num in str(inte)[::-1]:
	rev = rev + num

if negetiveflag:
	rev = "-" + rev

rev = int(rev)
print (rev)