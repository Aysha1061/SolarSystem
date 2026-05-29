from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import sys
import random
import math

# ======STATE===========
year = 0.0
day = 0.0
speed_multiplier = 1.0

# Camera
zoom = -50
angle_x = 20
angle_y = 30
last_mouse_x = 0
last_mouse_y = 0
mouse_dragging = False

# Slider
slider_dragging = False
SLIDER_X = 20
SLIDER_Y = 30
SLIDER_W = 160
SLIDER_H = 10
SPEED_MIN = 0.5
SPEED_MAX = 10.0

# Stars
random.seed(42)
stars = []
for _ in range(800):
    x = random.uniform(-150, 150)
    y = random.uniform(-150, 150)
    z = random.uniform(-150, 150)
    brightness = random.uniform(0.3, 1.0)
    dist = math.sqrt(x*x + y*y + z*z)
    b = brightness * (1.0 - dist / 300.0)
    b = max(0.15, b)
    tint = random.choice(['warm', 'cool', 'white'])
    stars.append((x, y, z, b, tint))


# ======= PLANET DATA =======
PLANETS = [
    {
        "name":        "Mercury",
        "distance":    4.0,
        "size":        0.25,
        "color":       (0.72, 0.52, 0.32),
        "orbit_speed": 2.0,
        "day_speed":   0.5,
        "tilt":        0.03,
        "shininess":   8.0,
        "specular":    (0.08, 0.06, 0.04),
        "moons": [],
    },
    {
        "name":        "Venus",
        "distance":    6.0,
        "size":        0.45,
        "color":       (1.0, 0.82, 0.42),
        "orbit_speed": 1.6,
        "day_speed":   -0.3,
        "tilt":        177.4,
        "shininess":   110.0,
        "specular":    (0.95, 0.85, 0.55),
        "moons": [],
    },
    {
        "name":        "Earth",
        "distance":    8.5,
        "size":        0.5,
        "color":       (0.18, 0.48, 0.98),
        "orbit_speed": 1.0,
        "day_speed":   2.0,
        "tilt":        23.5,
        "shininess":   95.0,
        "specular":    (0.45, 0.65, 1.0),
        "moons": [
            {"dist": 1.2, "size": 0.18, "color": (0.80, 0.80, 0.78), "speed": 4.0}
        ],
    },
    {
        "name":        "Mars",
        "distance":    11.5,
        "size":        0.35,
        "color":       (0.88, 0.30, 0.08),
        "orbit_speed": 0.8,
        "day_speed":   1.9,
        "tilt":        25.2,
        "shininess":   14.0,
        "specular":    (0.22, 0.08, 0.04),
        "moons": [
            {"dist": 0.7, "size": 0.08, "color": (0.60, 0.50, 0.40), "speed": 8.0},
            {"dist": 1.0, "size": 0.06, "color": (0.58, 0.48, 0.38), "speed": 5.0},
        ],
    },
    {
        "name":        "Jupiter",
        "distance":    16.0,
        "size":        1.3,
        "color":       (0.85, 0.72, 0.55),
        "orbit_speed": 0.4,
        "day_speed":   4.0,
        "tilt":        3.1,
        "shininess":   48.0,
        "specular":    (0.55, 0.48, 0.32),
        "moons": [
            {"dist": 1.8, "size": 0.12, "color": (0.90, 0.82, 0.62), "speed": 6.0},
            {"dist": 2.3, "size": 0.14, "color": (0.72, 0.72, 0.82), "speed": 4.5},
            {"dist": 2.9, "size": 0.16, "color": (0.62, 0.52, 0.42), "speed": 3.0},
            {"dist": 3.5, "size": 0.13, "color": (0.72, 0.62, 0.52), "speed": 2.0},
        ],
    },
    {
        "name":        "Saturn",
        "distance":    22.0,
        "size":        1.05,
        "color":       (0.92, 0.87, 0.62),
        "orbit_speed": 0.3,
        "day_speed":   3.5,
        "tilt":        26.7,
        "shininess":   60.0,
        "specular":    (0.65, 0.60, 0.35),
        "has_ring":    True,
        "moons": [
            {"dist": 2.5, "size": 0.14, "color": (0.88, 0.80, 0.68), "speed": 3.0},
        ],
    },
    {
        "name":        "Uranus",
        "distance":    28.0,
        "size":        0.75,
        "color":       (0.48, 0.85, 0.95),
        "orbit_speed": 0.2,
        "day_speed":   -2.0,
        "tilt":        97.8,
        "shininess":   85.0,
        "specular":    (0.42, 0.88, 0.98),
        "moons": [
            {"dist": 1.2, "size": 0.08, "color": (0.75, 0.80, 0.85), "speed": 4.0},
            {"dist": 1.6, "size": 0.07, "color": (0.72, 0.78, 0.82), "speed": 2.5},
        ],
    },
    {
        "name":        "Neptune",
        "distance":    34.0,
        "size":        0.7,
        "color":       (0.18, 0.28, 0.92),
        "orbit_speed": 0.1,
        "day_speed":   2.2,
        "tilt":        28.3,
        "shininess":   125.0,
        "specular":    (0.28, 0.38, 1.0),
        "moons": [
            {"dist": 1.1, "size": 0.1, "color": (0.65, 0.70, 0.78), "speed": 3.5},
        ],
    },
    {
        "name":        "Pluto",
        "distance":    40.0,
        "size":        0.18,
        "color":       (0.80, 0.70, 0.60),
        "orbit_speed": 0.07,
        "day_speed":   -0.5,
        "tilt":        122.5,
        "shininess":   6.0,
        "specular":    (0.10, 0.08, 0.06),
        "moons": [
            {"dist": 0.5, "size": 0.09, "color": (0.75, 0.70, 0.65), "speed": 2.0},
        ],
    },
]

planet_screen_positions = {}

# ========== MATERIAL =========
def set_material(r, g, b, emission=False, specular=None, shininess=60.0):
    glMaterialfv(GL_FRONT, GL_AMBIENT_AND_DIFFUSE, [r, g, b, 1.0])
    if emission:
        glMaterialfv(GL_FRONT, GL_EMISSION, [r*0.7, g*0.65, b*0.25, 1.0])
    else:
        glMaterialfv(GL_FRONT, GL_EMISSION, [0, 0, 0, 1])
    if specular is not None:
        glMaterialfv(GL_FRONT, GL_SPECULAR, [*specular, 1.0])
        glMaterialf(GL_FRONT,  GL_SHININESS, min(shininess, 128.0))
    else:
        glMaterialfv(GL_FRONT, GL_SPECULAR, [0.35, 0.35, 0.35, 1.0])
        glMaterialf(GL_FRONT,  GL_SHININESS, min(shininess, 128.0))


# ======= ATMOSPHERE =========
def draw_atmosphere(radius, r, g, b, layers=5):
    glDisable(GL_LIGHTING)
    glEnable(GL_BLEND)
    glDepthMask(GL_FALSE)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE)

    for i in range(layers):
        t     = i / (layers - 1)
        scale = 1.06 + t * 0.28
        alpha = 0.32 * math.exp(-3.5 * t)
        glColor4f(r, g, b, alpha)
        glutSolidSphere(radius * scale, 36, 36)

    glColor4f(min(r + 0.2, 1.0), min(g + 0.15, 1.0), min(b + 0.1, 1.0), 0.08)
    glutSolidSphere(radius * 1.07, 36, 36)

    glDepthMask(GL_TRUE)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    glEnable(GL_LIGHTING)


# ========= INIT =========
def init():
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_LIGHTING)
    glEnable(GL_NORMALIZE)

    glEnable(GL_LIGHT0)
    glLightfv(GL_LIGHT0, GL_POSITION, [0, 0, 0, 1])
    glLightfv(GL_LIGHT0, GL_DIFFUSE,  [1.0, 0.94, 0.78, 1.0])
    glLightfv(GL_LIGHT0, GL_SPECULAR, [1.0, 0.98, 0.90, 1.0])
    glLightfv(GL_LIGHT0, GL_AMBIENT,  [0.015, 0.015, 0.03, 1.0])
    glLightf(GL_LIGHT0, GL_CONSTANT_ATTENUATION,  1.0)
    glLightf(GL_LIGHT0, GL_LINEAR_ATTENUATION,    0.002)
    glLightf(GL_LIGHT0, GL_QUADRATIC_ATTENUATION, 0.00006)

    glEnable(GL_LIGHT1)
    glLightfv(GL_LIGHT1, GL_POSITION, [0, 80, -60, 1])
    glLightfv(GL_LIGHT1, GL_DIFFUSE,  [0.05, 0.06, 0.16, 1.0])
    glLightfv(GL_LIGHT1, GL_SPECULAR, [0.01, 0.01, 0.06, 1.0])
    glLightfv(GL_LIGHT1, GL_AMBIENT,  [0.0,  0.0,  0.0,  1.0])

    glEnable(GL_LIGHT2)
    glLightfv(GL_LIGHT2, GL_POSITION, [-60, -20, 40, 1])
    glLightfv(GL_LIGHT2, GL_DIFFUSE,  [0.09, 0.05, 0.02, 1.0])
    glLightfv(GL_LIGHT2, GL_SPECULAR, [0.05, 0.03, 0.01, 1.0])
    glLightfv(GL_LIGHT2, GL_AMBIENT,  [0.0,  0.0,  0.0,  1.0])

    glShadeModel(GL_SMOOTH)
    glDisable(GL_FOG)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    glEnable(GL_POINT_SMOOTH)
    glHint(GL_POINT_SMOOTH_HINT, GL_NICEST)
    glEnable(GL_LINE_SMOOTH)
    glHint(GL_LINE_SMOOTH_HINT, GL_NICEST)
    glClearColor(0.0, 0.0, 0.018, 1.0)


# ===== STARS ======
def draw_stars():
    glDisable(GL_LIGHTING)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE)

    glPointSize(2.5)
    glBegin(GL_POINTS)
    for (x, y, z, b, tint) in stars:
        if b > 0.6:
            if tint == 'warm':
                glColor4f(1.0, 0.92, 0.75, b)
            elif tint == 'cool':
                glColor4f(0.80, 0.88, 1.0, b)
            else:
                glColor4f(1.0, 1.0, 1.0, b)
            glVertex3f(x, y, z)
    glEnd()

    glPointSize(1.5)
    glBegin(GL_POINTS)
    for (x, y, z, b, tint) in stars:
        if b <= 0.6:
            if tint == 'warm':
                glColor4f(1.0, 0.88, 0.70, b)
            elif tint == 'cool':
                glColor4f(0.75, 0.85, 1.0, b)
            else:
                glColor4f(0.95, 0.95, 1.0, b)
            glVertex3f(x, y, z)
    glEnd()

    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    glEnable(GL_LIGHTING)


# ====== ORBIT RINGS ===========
def draw_orbit(radius):
    glDisable(GL_LIGHTING)
    glLineStipple(1, 0xAAAA)
    glEnable(GL_LINE_STIPPLE)
    glColor4f(0.38, 0.40, 0.58, 0.28)
    glBegin(GL_LINE_LOOP)
    for i in range(200):
        angle = 2 * math.pi * i / 200
        glVertex3f(radius * math.cos(angle), 0, radius * math.sin(angle))
    glEnd()
    glDisable(GL_LINE_STIPPLE)
    glEnable(GL_LIGHTING)


# ====== SUN =======
def draw_sun():
    glDisable(GL_LIGHTING)
    glDisable(GL_DEPTH_TEST)
    glEnable(GL_BLEND)

    glBlendFunc(GL_SRC_ALPHA, GL_ONE)

    corona_outer = [
        (9.0, 0.004, 1.00, 0.55, 0.10),
        (7.5, 0.008, 1.00, 0.45, 0.05),
        (6.2, 0.015, 1.00, 0.42, 0.02),
    ]
    for radius, alpha, r, g, b in corona_outer:
        glColor4f(r, g, b, alpha)
        glutSolidSphere(radius, 32, 32)

    corona_inner = [
        (5.0, 0.028, 1.00, 0.60, 0.08),
        (4.0, 0.055, 1.00, 0.72, 0.15),
        (3.2, 0.095, 1.00, 0.80, 0.22),
        (2.7, 0.145, 1.00, 0.86, 0.30),
        (2.3, 0.200, 1.00, 0.90, 0.38),
    ]
    for radius, alpha, r, g, b in corona_inner:
        glColor4f(r, g, b, alpha)
        glutSolidSphere(radius, 40, 40)

    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_LIGHTING)

    set_material(1.0, 0.88, 0.22, emission=True,
                 specular=(1.0, 0.98, 0.80), shininess=128.0)
    glutSolidSphere(2.0, 64, 64)
    set_material(1, 1, 1)


# ======= ASTEROID BELT ==========
asteroid_belt = []
for _ in range(220):
    ang   = random.uniform(0, 2 * math.pi)
    r     = random.uniform(12.8, 14.8)
    y_off = random.uniform(-0.35, 0.35)
    sz    = random.uniform(0.04, 0.13)
    br    = random.uniform(0.42, 0.68)
    asteroid_belt.append((ang, r, y_off, sz, br))

def draw_asteroid_belt():
    for (ang, r, y_off, sz, br) in asteroid_belt:
        set_material(br*0.52, br*0.48, br*0.42,
                     specular=(0.06, 0.05, 0.04), shininess=4.0)
        glPushMatrix()
        glRotatef(math.degrees(ang) + year * 0.15, 0, 1, 0)
        glTranslatef(r, y_off, 0)
        glutSolidSphere(sz, 6, 6)
        glPopMatrix()


# ====== SATURN RING =============
def draw_saturn_ring():
    glDisable(GL_LIGHTING)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    glDepthMask(GL_FALSE)
    quadric = gluNewQuadric()
    gluQuadricDrawStyle(quadric, GLU_FILL)
    glRotatef(90, 1, 0, 0)

    for i in range(7):
        inner = 1.45 + i * 0.10
        outer = inner + 0.09
        alpha = 0.55 - i * 0.04
        glColor4f(0.95, 0.90, 0.75, max(0.12, alpha))
        gluDisk(quadric, inner, outer, 72, 1)

    glColor4f(0.0, 0.0, 0.0, 0.0)
    gluDisk(quadric, 2.15, 2.28, 72, 1)

    for i in range(6):
        inner = 2.28 + i * 0.11
        outer = inner + 0.10
        alpha = 0.35 - i * 0.030
        glColor4f(0.92, 0.86, 0.68, max(0.06, alpha))
        gluDisk(quadric, inner, outer, 72, 1)

    glColor4f(0.98, 0.95, 0.88, 0.20)
    gluDisk(quadric, 2.95, 3.02, 72, 1)

    gluDeleteQuadric(quadric)
    glDepthMask(GL_TRUE)
    glEnable(GL_LIGHTING)


# ========= MOON =======
def draw_moon(moon, day_val):
    glPushMatrix()
    glRotatef(day_val * moon["speed"], 0, 1, 0)
    glTranslatef(moon["dist"], 0, 0)
    c = moon["color"]
    set_material(c[0], c[1], c[2],
                 specular=(0.18, 0.18, 0.16), shininess=18.0)
    glutSolidSphere(moon["size"], 24, 24)
    glPopMatrix()


# ====== SCREEN POS =========
def get_screen_pos(wx, wy, wz):
    mv       = (GLdouble * 16)()
    proj     = (GLdouble * 16)()
    viewport = (GLint * 4)()
    glGetDoublev(GL_MODELVIEW_MATRIX,  mv)
    glGetDoublev(GL_PROJECTION_MATRIX, proj)
    glGetIntegerv(GL_VIEWPORT,         viewport)
    return gluProject(wx, wy, wz, mv, proj, viewport)


# ========= PLANET ========
ATM = {
    "Venus":   (1.00, 0.88, 0.42),
    "Earth":   (0.28, 0.58, 1.00),
    "Mars":    (0.88, 0.38, 0.14),
    "Jupiter": (0.92, 0.80, 0.62),
    "Saturn":  (0.95, 0.88, 0.58),
    "Uranus":  (0.48, 0.92, 1.00),
    "Neptune": (0.22, 0.38, 1.00),
}

def draw_planet(index, pdata):
    global year, day
    glPushMatrix()
    glRotatef(year * pdata["orbit_speed"], 0, 1, 0)
    glTranslatef(pdata["distance"], 0, 0)

    screen = get_screen_pos(0.0, 0.0, 0.0)
    if screen:
        sx, sy, sz = screen
        planet_screen_positions[index] = (sx, sy, pdata["size"]) if 0.0 < sz < 1.0 else None
    else:
        planet_screen_positions[index] = None

    atm = ATM.get(pdata["name"])
    if atm:
        atm_layers = 6 if pdata["name"] in ("Venus", "Jupiter", "Neptune") else 5
        draw_atmosphere(pdata["size"], *atm, layers=atm_layers)

    glRotatef(pdata["tilt"],             0, 0, 1)
    glRotatef(day * pdata["day_speed"],  0, 1, 0)

    c = pdata["color"]
    set_material(c[0], c[1], c[2],
                 specular=pdata["specular"],
                 shininess=pdata["shininess"])
    glutSolidSphere(pdata["size"], 56, 56)

    if pdata.get("has_ring"):
        draw_saturn_ring()

    for moon in pdata.get("moons", []):
        draw_moon(moon, day)

    glPopMatrix()


# ====== HUD TEXT ========
def draw_text_2d(x, y, text, r=1, g=1, b=1, font=GLUT_BITMAP_9_BY_15):
    glDisable(GL_LIGHTING)
    glDisable(GL_DEPTH_TEST)
    glMatrixMode(GL_PROJECTION); glPushMatrix(); glLoadIdentity()
    gluOrtho2D(0, glutGet(GLUT_WINDOW_WIDTH), 0, glutGet(GLUT_WINDOW_HEIGHT))
    glMatrixMode(GL_MODELVIEW); glPushMatrix(); glLoadIdentity()
    glColor3f(r, g, b)
    glRasterPos2f(x, y)
    for ch in text:
        glutBitmapCharacter(font, ord(ch))
    glPopMatrix(); glMatrixMode(GL_PROJECTION); glPopMatrix()
    glMatrixMode(GL_MODELVIEW)
    glEnable(GL_DEPTH_TEST); glEnable(GL_LIGHTING)


# ===== SLIDER =======
def draw_slider():
    w = glutGet(GLUT_WINDOW_WIDTH); h = glutGet(GLUT_WINDOW_HEIGHT)
    glDisable(GL_LIGHTING); glDisable(GL_DEPTH_TEST)
    glMatrixMode(GL_PROJECTION); glPushMatrix(); glLoadIdentity()
    gluOrtho2D(0, w, 0, h)
    glMatrixMode(GL_MODELVIEW); glPushMatrix(); glLoadIdentity()

    glColor3f(0.75, 0.85, 1.0)
    glRasterPos2f(SLIDER_X, SLIDER_Y + 18)
    for ch in "Speed":
        glutBitmapCharacter(GLUT_BITMAP_8_BY_13, ord(ch))

    glEnable(GL_BLEND); glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    glColor4f(0.15, 0.18, 0.28, 0.85)
    glBegin(GL_QUADS)
    glVertex2f(SLIDER_X, SLIDER_Y); glVertex2f(SLIDER_X+SLIDER_W, SLIDER_Y)
    glVertex2f(SLIDER_X+SLIDER_W, SLIDER_Y+SLIDER_H); glVertex2f(SLIDER_X, SLIDER_Y+SLIDER_H)
    glEnd()
    ratio  = (speed_multiplier - SPEED_MIN) / (SPEED_MAX - SPEED_MIN)
    fill_w = ratio * SLIDER_W
    glColor4f(0.28, 0.78, 0.52, 0.92)
    glBegin(GL_QUADS)
    glVertex2f(SLIDER_X, SLIDER_Y); glVertex2f(SLIDER_X+fill_w, SLIDER_Y)
    glVertex2f(SLIDER_X+fill_w, SLIDER_Y+SLIDER_H); glVertex2f(SLIDER_X, SLIDER_Y+SLIDER_H)
    glEnd()
    hx = SLIDER_X + fill_w
    glColor4f(1.0, 1.0, 1.0, 1.0)
    glBegin(GL_QUADS)
    glVertex2f(hx-4, SLIDER_Y-3); glVertex2f(hx+4, SLIDER_Y-3)
    glVertex2f(hx+4, SLIDER_Y+SLIDER_H+3); glVertex2f(hx-4, SLIDER_Y+SLIDER_H+3)
    glEnd()
    glColor3f(1.0, 1.0, 0.6)
    glRasterPos2f(SLIDER_X+SLIDER_W+10, SLIDER_Y+2)
    for ch in f"x{speed_multiplier:.1f}":
        glutBitmapCharacter(GLUT_BITMAP_8_BY_13, ord(ch))

    glPopMatrix(); glMatrixMode(GL_PROJECTION); glPopMatrix()
    glMatrixMode(GL_MODELVIEW)
    glEnable(GL_DEPTH_TEST); glEnable(GL_LIGHTING)


# ======= LABELS ===========
def draw_planet_labels():
    for index, pdata in enumerate(PLANETS):
        pos = planet_screen_positions.get(index)
        if pos is None: continue
        sx, sy, sz = pos
        draw_text_2d(sx+5, sy+sz*20+8, pdata["name"], 0.75, 0.90, 1.0, GLUT_BITMAP_8_BY_13)


# ======= HUD ==========
def draw_hud():
    w = glutGet(GLUT_WINDOW_WIDTH); h = glutGet(GLUT_WINDOW_HEIGHT)
    draw_text_2d(w//2-110, h-25, "SOLAR SYSTEM",
                 1.0, 0.85, 0.2, GLUT_BITMAP_HELVETICA_18)
    for i, line in enumerate(["+/-  or Scroll : Zoom In/Out",
                               "Arrow Keys / Mouse Drag : Rotate"]):
        draw_text_2d(10, 60+i*17, line, 0.55, 0.65, 0.75, GLUT_BITMAP_8_BY_13)
    draw_slider()
    draw_planet_labels()


# ====== DISPLAY ==========
def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    glTranslatef(0, 0, zoom)
    glRotatef(angle_x, 1, 0, 0)
    glRotatef(angle_y, 0, 1, 0)
    glLightfv(GL_LIGHT0, GL_POSITION, [0,   0,   0,  1])
    glLightfv(GL_LIGHT1, GL_POSITION, [0,  80, -60,  1])
    glLightfv(GL_LIGHT2, GL_POSITION, [-60,-20,  40,  1])
    draw_stars()
    draw_sun()
    for p in PLANETS:
        draw_orbit(p["distance"])
    draw_asteroid_belt()
    for i, p in enumerate(PLANETS):
        draw_planet(i, p)
    draw_hud()
    glutSwapBuffers()


# ======== UPDATE =========
def update(value):
    global year, day
    year += 0.3 * speed_multiplier
    day  += 1.2 * speed_multiplier
    glutPostRedisplay()
    glutTimerFunc(16, update, 0)


# ==================== SLIDER HELPERS ====================
def on_slider(mx, my):
    h  = glutGet(GLUT_WINDOW_HEIGHT)
    sy = h - my
    return (SLIDER_X-5 <= mx <= SLIDER_X+SLIDER_W+5 and
            SLIDER_Y-5 <= sy <= SLIDER_Y+SLIDER_H+5)

def update_speed_from_mouse(mx):
    global speed_multiplier
    ratio = max(0.0, min(1.0, (mx-SLIDER_X)/SLIDER_W))
    speed_multiplier = SPEED_MIN + ratio*(SPEED_MAX-SPEED_MIN)
    speed_multiplier = round(speed_multiplier*2)/2


# ==================== INPUT ====================
def keyboard(key, x, y):
    global zoom
    if key in (b'+', b'='): zoom += 2
    elif key in (b'-', b'_'): zoom -= 2
    glutPostRedisplay()

def special_keys(key, x, y):
    global angle_x, angle_y
    if   key == GLUT_KEY_UP:    angle_x -= 3
    elif key == GLUT_KEY_DOWN:  angle_x += 3
    elif key == GLUT_KEY_LEFT:  angle_y -= 3
    elif key == GLUT_KEY_RIGHT: angle_y += 3
    glutPostRedisplay()

def mouse_button(button, state, x, y):
    global last_mouse_x, last_mouse_y, mouse_dragging, zoom, slider_dragging
    if button == GLUT_LEFT_BUTTON:
        if state == GLUT_DOWN:
            if on_slider(x, y):
                slider_dragging = True; update_speed_from_mouse(x)
            else:
                mouse_dragging = True; last_mouse_x, last_mouse_y = x, y
        else:
            slider_dragging = mouse_dragging = False
    if button == 3:   zoom += 2; glutPostRedisplay()
    elif button == 4: zoom -= 2; glutPostRedisplay()

def mouse_motion(x, y):
    global angle_x, angle_y, last_mouse_x, last_mouse_y
    if slider_dragging:
        update_speed_from_mouse(x); glutPostRedisplay()
    elif mouse_dragging:
        angle_y += (x-last_mouse_x)*0.4
        angle_x += (y-last_mouse_y)*0.4
        last_mouse_x, last_mouse_y = x, y
        glutPostRedisplay()

def reshape(w, h):
    if h == 0: h = 1
    glViewport(0, 0, w, h)
    glMatrixMode(GL_PROJECTION); glLoadIdentity()
    gluPerspective(60, w/h, 0.5, 300)
    glMatrixMode(GL_MODELVIEW)


# ==================== MAIN ====================
def main():
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(1100, 750)
    glutCreateWindow(b"Solar System")
    init()
    glutDisplayFunc(display)
    glutReshapeFunc(reshape)
    glutKeyboardFunc(keyboard)
    glutSpecialFunc(special_keys)
    glutMouseFunc(mouse_button)
    glutMotionFunc(mouse_motion)
    glutTimerFunc(16, update, 0)
    glutMainLoop()

if __name__ == "__main__":
    main()