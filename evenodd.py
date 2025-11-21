def sum(n,even,odd):
    if n%2==0:
        return even
    else:
        return odd

n=int(input("enter the number:"))
even_number="even"
odd_number="odd"

result=sum(n,even_number,odd_number)
print("the number is:",result)            
