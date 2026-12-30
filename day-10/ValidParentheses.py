#Valid Parentheses

parenth = "([)]"
parenthesis = {
		"{":"}",
		"[":"]",
		"(":")",
		}
total = len(parenth)
result = False
highest = total//2
lowest = highest - 1

if total % 2 == 0:
    while  lowest >=0 and highest < total:
        if parenthesis[parenth[lowest]] == parenth[highest]:
            highest = highest + 1
            lowest = lowest - 1
            result = True
        else:
            result = False
            break


print(result)