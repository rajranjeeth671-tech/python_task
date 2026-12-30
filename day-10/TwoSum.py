#Two Sum
list = [1,2,3,4,5]
targetNum = 9
init = 1

for i in range(len(list)):
	for x in range(init , len(list)):
		if list[i] + list[x] == targetNum :
			print (i , x)
			break
	init = init + 1

