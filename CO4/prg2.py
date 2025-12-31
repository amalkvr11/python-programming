class student:
def __init__(self,name,mark1,mark2):
    self.name=name
    self.mark1=mark1
    self.mark2=mark2
def total(self):
    return self.mark1+self.mark2
name=input(&quot;Enter student name: &quot;)
mark1=int(input(&quot;Enter mark 1: &quot;))
mark2=int(input(&quot;Enter mark 2: &quot;))
s1=student(name,mark1,mark2)
print(&quot;Name of student= &quot;,s1.name)
print(&quot;Total Marks= &quot;,s1.total())