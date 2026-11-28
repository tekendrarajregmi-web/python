# the Rectangle class
class Rectangle:
	def __init__(self,width,height):
		self.width = width
		self.height = height
	
	def area(self):
		return f"Area: {self.width * self.height}"

# an object
r1 = Rectangle(5,4)

# area
print(r1.area())
