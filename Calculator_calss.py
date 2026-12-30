#Calculator calss
# With default constructor
# Methods available properly

class Calci:
	a = 0 #Instance variable
	b = 0 #Instance variable

	def __init__(self, num1=0, num2=0):
		self.a = num1
		self.b = num2
		print("---Starting the 2 digit calculator---")
	
	def add(self):
		return self.a + self.b
	
	def mul(self):
		return self.a * self.b

	def sub(self):
		return self.a - self.b

	def divi(self):
		return self.a / self.b

 
calci_referance = Calci(20, 5)

print("Different arithmetic operations for 2 numbers 20 and 5")
print("Addition:", str(calci_referance.add()))
print("Multiplication:",str(calci_referance.mul()))
print("Subtraction:",str(calci_referance.sub()))
print("Division:", str(calci_referance.divi()))
