#Binary search

list = [1,3,4,6,10,12]
numberToFind = 100
index = -1

if numberToFind in list:
	index = list.index(numberToFind)

print("using index method:",str(index))

#Binary search implementation
manual_index = -1
low = 0
high = len(list) - 1
while low <= high:
	mid = (low + high) // 2
	if list[mid] == numberToFind:
		manual_index = mid
		break
	elif list[mid] < numberToFind:
		low = mid + 1
	else:
		high = mid - 1

print("using manual binary search:", str(manual_index))