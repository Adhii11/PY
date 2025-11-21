class employee:
    def __init__(self,idno,name,role,salary):
        self.idno=idno
        self.name=name
        self.role=role
        self.salary=salary
    def displayemployee(self):
        print("idnumber:",self.idno)
        print("name of employe:",self.name)
        print("role in company:",self.role)
        print("salary:",self.salary)
employ1=employee(3021,"sunukki","supervisor","23lakh")
employ2=employee(4072,"jabbar","worker","15000")
employ1.displayemployee()
employ2.displayemployee()




