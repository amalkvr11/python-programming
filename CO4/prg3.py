class student:
def __init__(self,m1,m2):
    self.m1=m1
    self.m2=m2
def total(self):
 return self.m1+self.m2
#operator overloading for &quot;+&quot;
def __add__(self,other):
    total1=self.total()
    total2=other.total()
    return total1+total2
print(&quot;-------Marks of the first student-------- &quot;)
m11=int(input(&quot;Enter the marks for the first subject: &quot;))
m12=int(input(&quot;Enter the marks for the second subject: &quot;))
print(&quot;\n--------Marks of the second student-------- &quot;)
m21=int(input(&quot;Enter the marks for the first subject: &quot;))
m22=int(input(&quot;Enter the marks for the second subject: &quot;))
s1=student(m11,m12)
s2=student(m21,m22)
print(&quot;\nTotal marks of student 1= &quot;,s1.total())
print(&quot;Total marks of student 2= &quot;,s2.total())
ctotal=s1+s2
print(&quot;\nCombined total of both students: &quot;,ctotal)