class rectangle:
 def __init__(self,l,b):
    self.l=l
    self.b=b
 def area(self):
    return self.l*self.b
 def __lt__(self,other):
    return self.area()<other.area()
print(&quot;----------Rectangle 1----------&quot;)
l1=int(input(&quot;Enter the length: &quot;))
w1=int(input(&quot;Enter the breadth: &quot;))
print(&quot;\n----------Rectangle 2----------&quot;)
l2=int(input(&quot;Enter the length: &quot;))
w2=int(input(&quot;Enter the breadth: &quot;))
r1=rectangle(l1,w1)
r2=rectangle(l2,w2)
if r1&lt;r2:
  print(&quot;\nArea of rectangle 2 is greater&quot;)
else:
  print(&quot;\nArea of rectangle 1 is greater&quot;)