#Common Elements of Two Arrays
array1 = [1,2,3,4,5,8,9]
array2 = [6,7,8,9,1,5,2,3,4,6,7,8]
commonElements = []

for i in array1:
	if i in array2:
		commonElements =  commonElements + [i]

if len(commonElements) == 0:
	commonElements = -1

print (commonElements)