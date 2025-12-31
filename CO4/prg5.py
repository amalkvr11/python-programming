class student:
def __init__(self,name):
self.name=name
def display(self):
print(&quot;Name= &quot;,self.name)
class MCAStudent(student):
def __init__(self,name,sem):
super().__init__(name)
self.sem=sem
def show_details(self):
self.display()
print(&quot;Semester= &quot;,self.sem)
name=input(&quot;Enter the student name: &quot;)
sem=input(&quot;Enter the semester: &quot;)
s=MCAStudent(name,sem)
print(&quot;Student details are: &quot;)
s.show_details()