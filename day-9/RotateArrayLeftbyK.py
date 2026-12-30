#Rotate Array Left by K

rotaterarray = [1,2,3,4,5,6]
rotateby = 3
rotatecount = 0

while rotatecount < rotateby:
	rotaterarray.append(rotaterarray.pop(0))
	rotatecount += 1

print (rotaterarray)	

	