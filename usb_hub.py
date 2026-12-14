from pythonscad import *

# Создаем объекты
bottom = cube([17,12,2]).translate([0,0,0])

left = cube([2,12,9]).translate([-2,0,0])
right = cube([2,12,9]).translate([17,0,0])

left_top = cube([3,12,1]).translate([-2,0,8.5])
right_top = cube([3,12,1]).translate([16,0,8.5])

left_st = cube([4,1,5]).translate([-2,11,0])
right_st = cube([4,1,5]).translate([15,11,0])

c = cylinder(h=2, d1=4, d2=8, fn=50).translate([8.5,6,0])

result = bottom | left | right | left_top | right_top | left_st | right_st

show(result - c)