from pythonscad import *

# Создаем объекты
figure_1 = cube([200,3,30]).translate([0,0,0])

# Отверстие для доступа к портам: отступ 12мм от начала, длина 115мм, высота 18мм (по центру)
hole_r = 5  # радиус скругления краёв отверстия (при необходимости можно изменить)
hole = rounded_cube([125, 4 + 2 * hole_r, 12], r=hole_r)
hole = hole.translate([12, -hole_r, 8])

# Отверстие под сетевой кабель
net_holt = rounded_cube([20, 8, 12], r=2)
net_holt = net_holt.translate([26, -2, 4])

figure_1 = figure_1 - hole - net_holt
figure_2 = cube([195,20,3]).translate([0,0,0])

cc = cylinder(h=3, d1=10, d2=10, fn=50).translate([195,15,0])

ff = cube([5,15,3])
ff = ff.translate([195,0,0])

figure_2 = figure_2 + cc + ff

f3 = cube([200,30,4])
f3 = f3.translate([0,0,26])

c = cylinder(h=10, r=1.5, center=True, fn=20)
c = cylinder(h=4, d1=10, d2=4, fn=50)
c1 = c.translate([30,15,26])
c2 = c.translate([100,15,26])
c3 = c.translate([170,15,26])

d = cylinder(h=10, r=7, center=True, fn=50)
d1 = d.translate([30,20,3])
d2 = d.translate([100,20,3])
d3 = d.translate([170,20,3])

f3 = f3 - c1 - c2 - c3
figure_2 = figure_2 - d1 - d2 - d3

f4 = cube([3,20,30])
f4 = f4.translate([0,0,0])



result = figure_1 | figure_2 | f3 | f4
show(result)