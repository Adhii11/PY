class student:
    def __init__(self,rollno,name,course):
        self.rollno=rollno
        self.name=name
        self.course=course
    def displaystudent(self):
        print("roll number:",self.rollno)
        print("name:",self.name)
        print("course:",self.course)
stud1=student(3,"sunukki","CA")
stud2=student(5,"vishnu","BCA")
stud1.displaystudent()
stud2.displaystudent()
        
