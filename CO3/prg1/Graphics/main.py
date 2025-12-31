from graphics import rectangle,circle
from graphics.three_d import cuboid,sphere
length=5
width=3
print(&quot;Area of a rectangle= &quot;,rectangle.area(length,width))
print(&quot;Perimeter of a rectangle= &quot;,rectangle.perimeter(length,width))
radius=4
print(&quot;Area of a circle= &quot;,circle.area(radius))
print(&quot;Perimeter of a circle= &quot;,circle.perimeter(radius))
c_length=3
c_width=2
c_height=4
print(&quot;Surface area of cuboid=
&quot;,cuboid.surface_area(c_length,c_width,c_height))
print(&quot;Volume of cuboid= &quot;,cuboid.volume(c_length,c_width,c_height))
s_radius=2
print(&quot;Surface area of sphere= &quot;,sphere.surface_area(s_radius))
print(&quot;Volume of sphere= &quot;,sphere.volume(s_radius))