#Two Sum
list = [1,2,3,4,5]
targetNum = 7
init = 1

for i in range(len(list)):
	for x in range(i + 1 , len(list)):
		if list[i] + list[x] == targetNum :
			print (i , x)

