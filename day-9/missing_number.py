#Missing number
#(n(n+1)/2)-sum = missing number

n = 5
inputnum = [1,3,4,5]
total_sum = (n*(n+1))/2
sum_inputs = 0
for num in inputnum:
	sum_inputs = sum_inputs + num

print("missing number:", str(total_sum-sum_inputs))