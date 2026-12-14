from pythonscad import *

# ============================================================
# Основание-рамка под USB-переключатель
# ============================================================
# Рамка = основание ровно по размеру устройства (113 x 67 мм),
# крепится саморезами к столу. Устройство лежит на рамке сверху
# (закрывает проём) и удерживается защёлками, стоящими СНАРУЖИ
# рамки по внешнему краю, со всех 4 сторон (по 2 на сторону).

# ---------------- Габариты устройства ----------------
W = 113.0   # ширина (X)
D = 67.0    # глубина (Y)
H = 24.2    # толщина (Z)

extra = 0.5   # запас: основание делаем на 0.5 мм больше устройства
Weff = W + extra
Deff = D + extra

# ---------------- Рамка (основание) ----------------
frame_w = 10.0   # ширина полосы рамки
frame_t = 4.0    # высота (толщина) рамки

# ---------------- Крепёж (саморезы) ----------------
screw_d = 3.5    # отверстие под саморез
head_d  = 7.0    # цековка под головку
head_h  = 2.5    # глубина цековки

# ---------------- Защёлки ----------------
snap_w   = 8.0    # ширина защёлки (вдоль грани)
snap_t   = 2.0    # толщина защёлки
lip      = 2.0    # глубина зацепа под нижнюю грань
lip_h    = 2.0    # высота зацепа (скос 45°)
corner_offset = 5.0   # отступ защёлки от угла
gap      = 2.0    # свободный ход для защёлкивания
overlap  = 4.0    # на сколько защёлка заходит на полосу рамки (связь)

# ---------------- Производные ----------------
iw = Weff - 2 * frame_w   # проём по X
idp = Deff - 2 * frame_w  # проём по Y

device_bottom = frame_t + gap + H   # нижняя грань устройства в покое
snap_bottom   = device_bottom + lip_h

# ---------------- Рамка ----------------
outer = cube([Weff, Deff, frame_t]).translate([-Weff / 2, -Deff / 2, 0])
inner = cube([iw, idp, frame_t + 2]).translate([-iw / 2, -idp / 2, -1])
frame = outer - inner

# ---------------- Защёлки ----------------
# локально: u — внутрь (к центру устройства), z — вниз.
# После rotate([90,0,0]): внутрь -> +X, ширина -> -Y, вниз -> +Z.
overlap_poly = polygon(
    [[-snap_t, 0], [overlap, 0], [overlap, frame_t], [-snap_t, frame_t]]
)
wall_poly = polygon(
    [[-snap_t, frame_t], [0, frame_t], [0, snap_bottom], [-snap_t, snap_bottom]]
)
lip_poly = polygon(
    [[0, device_bottom], [lip, device_bottom], [0, snap_bottom]]
)


def extrude(p):
    return p.linear_extrude(height=snap_w).rotate([90, 0, 0])


snap = extrude(overlap_poly) | extrude(wall_poly) | extrude(lip_poly)

y_front = -Deff / 2 + corner_offset
y_back  =  Deff / 2 - corner_offset - snap_w
x_left  = -Weff / 2 + corner_offset
x_right =  Weff / 2 - corner_offset - snap_w

left = (
    snap.translate([-Weff / 2, y_front + snap_w, 0]) |
    snap.translate([-Weff / 2, y_back + snap_w, 0])
)
right = (
    snap.mirror([1, 0, 0]).translate([Weff / 2, y_front + snap_w, 0]) |
    snap.mirror([1, 0, 0]).translate([Weff / 2, y_back + snap_w, 0])
)
front = (
    snap.rotate([0, 0, 90]).translate([x_left, -Deff / 2, 0]) |
    snap.rotate([0, 0, 90]).translate([x_right, -Deff / 2, 0])
)
back = (
    snap.rotate([0, 0, -90]).translate([x_left + snap_w, Deff / 2, 0]) |
    snap.rotate([0, 0, -90]).translate([x_right + snap_w, Deff / 2, 0])
)

# ---------------- Отверстия под саморезы ----------------
bx = Weff / 2 - frame_w / 2   # центр левой/правой полосы
by = Deff / 2 - frame_w / 2   # центр передней/задней полосы
holes = None
for px, py in ((bx, 0), (-bx, 0), (0, by), (0, -by)):
    through = cylinder(h=frame_t + 2, r=screw_d / 2, center=True).translate(
        [px, py, frame_t / 2]
    )
    head = cylinder(h=head_h, r=head_d / 2).translate(
        [px, py, frame_t - head_h]
    )
    pair = through | head
    holes = pair if holes is None else holes | pair

# ---------------- Сборка ----------------
result = frame | left | right | front | back
result = result - holes

show(result)
