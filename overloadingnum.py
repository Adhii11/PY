class Number:
    def __int__(self,value):
        self.value=value
    def __add__(self,other):
        return self.value+other.value
n1=int(input("enter the first number:"))
n2=int(input("enter the second number:"))
print(n1+n2)
