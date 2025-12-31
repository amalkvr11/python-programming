class student:
def __init__(self,name,rollno,marks):
self.name=name
self.rollno=rollno
self.marks=marks
def display(self):
print(self.name, self.rollno,self.marks)
def update_marks(self,new_marks):
self.marks=new_marks
name=input(&quot;Enter student name: &quot;)
rollno=input(&quot;Enter roll no: &quot;)
marks=int(input(&quot;Enter marks: &quot;))
s1=student(name,rollno,marks)
s1.display()
new_marks=int(input(&quot;Enter new marks to update: &quot;))
s1.update_marks(new_marks)
s1.display()