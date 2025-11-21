class rectangle:
    def getData(self,length,breadth):
        self.length=length 
        self.breadth=breadth
    def area(self,length,breadth):
        area=self.length*self.breadth
        print("the area of the rectangle:",area)
    def perimeter(self,length,breadth):
        perimeter=2*(self.length+self.breadth)
        print("perimeter of the rectangle:",perimeter)
l=int(input("enter the length of the rectangle:"))
b=int(input("enter the breadth of the rectangle:"))
print("Result:")
obj=rectangle()
obj.getData(l,b)
obj.area(l,b)
obj.perimeter(l,b)




