"""Wordless standoff: round robot vacuum vs one stubborn sock, western style.

Draws a 1024x1024 PNG (no words anywhere) to /output/entry.png when that
directory exists, otherwise next to this script as entry.png.
"""
import math
import os
import random

from PIL import Image, ImageDraw

W = H = 1024
random.seed(11)
img = Image.new("RGB", (W, H), (246, 205, 150))
d = ImageDraw.Draw(img, "RGBA")

# --- living-room wall, warm late-afternoon light ---
for y in range(0, 640):
    t = y / 640
    d.line([(0, y), (W, y)], fill=(int(250 - 18 * t), int(214 - 30 * t), int(160 - 34 * t)))
# window with low sun (left), blinds slats
d.rounded_rectangle([70, 80, 400, 470], 18, fill=(255, 176, 92), outline=(146, 96, 58), width=14)
d.ellipse([150, 250, 330, 430], fill=(255, 224, 140))
for y in range(105, 465, 46):
    d.line([(78, y), (392, y + 26)], fill=(196, 128, 74, 190), width=13)
d.line([(235, 88), (235, 462)], fill=(146, 96, 58), width=10)
# picture frame (abstract cactus, no text) right wall
d.rounded_rectangle([700, 105, 940, 360], 10, fill=(252, 238, 205), outline=(120, 78, 46), width=12)
d.rounded_rectangle([795, 175, 845, 325], 24, fill=(88, 150, 96))
d.rounded_rectangle([748, 215, 795, 262], 20, fill=(88, 150, 96))
d.rounded_rectangle([845, 195, 892, 245], 20, fill=(88, 150, 96))
d.ellipse([728, 130, 782, 184], fill=(245, 170, 60))
# sofa back behind the duel ground
d.rounded_rectangle([430, 400, 1010, 650], 55, fill=(126, 92, 128), outline=(96, 66, 100), width=8)
d.rounded_rectangle([470, 440, 660, 600], 40, fill=(142, 106, 144))
d.rounded_rectangle([690, 440, 880, 600], 40, fill=(142, 106, 144))
d.rounded_rectangle([880, 470, 1000, 650], 45, fill=(110, 78, 114))
d.rounded_rectangle([520, 480, 640, 590], 28, fill=(232, 150, 84))  # cushion

# --- wooden floor + big rug (the duelling ground) ---
d.rectangle([0, 640, W, H], fill=(178, 124, 78))
for x in range(-200, W + 200, 150):
    d.line([(x, 640), (x - 110, H)], fill=(150, 100, 60), width=6)
d.polygon([(90, 700), (934, 700), (1010, 990), (14, 990)], fill=(172, 64, 58))
d.polygon([(140, 728), (884, 728), (945, 958), (79, 958)], fill=(196, 84, 70))
d.polygon([(200, 756), (824, 756), (872, 926), (152, 926)], fill=(222, 178, 120))
for i in range(9):  # rug diamond pattern
    cx = 250 + i * 66
    d.polygon([(cx, 800), (cx + 26, 838), (cx, 876), (cx - 26, 838)], outline=(172, 64, 58), width=5)
# long dramatic shadows stretching right from both duellists
d.polygon([(210, 905), (640, 952), (640, 978), (230, 935)], fill=(90, 40, 34, 110))
d.polygon([(760, 905), (1005, 940), (1005, 962), (775, 930)], fill=(90, 40, 34, 110))
# dust motes in the sunbeam
for _ in range(90):
    x, y = random.randrange(60, 760), random.randrange(120, 760)
    r = random.randrange(2, 6)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 240, 200, 120))
# tumbleweed of dust/hair rolling between them
for cx, cy, r in [(512, 845, 46), (512, 845, 32), (512, 845, 18)]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(150, 118, 84), width=5)
for a in range(0, 360, 30):
    x2 = 512 + 52 * math.cos(math.radians(a)); y2 = 845 + 52 * math.sin(math.radians(a))
    d.line([(512, 845), (x2, y2)], fill=(150, 118, 84), width=4)
d.arc([400, 800, 470, 880], 300, 60, fill=(150, 118, 84, 160), width=5)  # motion swirl

# --- LEFT: round robot vacuum, cowboy hat, narrowed sensor eyes ---
vx, vy = 255, 845  # centre
d.ellipse([vx - 165, vy - 78, vx + 165, vy + 82], fill=(52, 56, 68))          # body side
d.ellipse([vx - 165, vy - 108, vx + 165, vy + 52], fill=(238, 240, 244), outline=(52, 56, 68), width=7)  # top disc
d.ellipse([vx - 128, vy - 92, vx + 128, vy + 34], outline=(190, 198, 210), width=6)
d.ellipse([vx - 46, vy - 128, vx + 46, vy - 52], fill=(70, 76, 92), outline=(40, 44, 56), width=6)  # lidar turret
d.ellipse([vx - 16, vy - 112, vx + 16, vy - 80], fill=(240, 90, 80))          # red sensor eye
# angry narrowed eyes on the front bumper
for ex in (vx + 70, vx + 122):
    d.line([(ex - 22, vy + 30), (ex + 20, vy + 44)], fill=(255, 210, 90), width=12)  # slanted brow light
    d.ellipse([ex - 10, vy + 46, ex + 10, vy + 66], fill=(255, 240, 200))
d.line([(vx + 58, vy + 74), (vx + 138, vy + 68)], fill=(255, 210, 90), width=8)  # grim mouth light
# side brush bristles spinning
for a in range(-50, 80, 22):
    x2 = vx + 150 + 42 * math.cos(math.radians(a)); y2 = vy + 66 + 20 * math.sin(math.radians(a))
    d.line([(vx + 148, vy + 64), (x2, y2)], fill=(240, 200, 90), width=6)
# cowboy hat tilted on the turret
d.polygon([(vx - 120, vy - 118), (vx + 118, vy - 146), (vx + 96, vy - 108), (vx - 92, vy - 86)], fill=(150, 102, 58), outline=(110, 72, 38))
d.polygon([(vx - 62, vy - 122), (vx - 40, vy - 196), (vx + 44, vy - 208), (vx + 66, vy - 138)], fill=(170, 118, 66), outline=(110, 72, 38))
d.polygon([(vx - 58, vy - 134), (vx + 62, vy - 150), (vx + 66, vy - 138), (vx - 62, vy - 122)], fill=(96, 58, 34))
# sweat drop of tension
d.polygon([(vx - 150, vy - 150), (vx - 132, vy - 108), (vx - 168, vy - 108)], fill=(120, 200, 240))
d.ellipse([vx - 168, vy - 122, vx - 132, vy - 92], fill=(120, 200, 240))

# --- RIGHT: one stubborn striped sock standing its ground ---
sx, sy = 790, 900  # base
# sock body: leg up, heel, toe pointing left toward the vacuum
# leg (vertical) + foot (horizontal, toe pointing left), overlapping = one sock
d.rectangle([sx - 8, sy - 300, sx + 96, sy + 22], fill=(245, 245, 240))
d.polygon([(sx + 96, sy - 70), (sx + 96, sy + 22), (sx - 100, sy + 22),
           (sx - 146, sy - 2), (sx - 128, sy - 44), (sx - 30, sy - 58)],
          fill=(245, 245, 240))
d.line([(sx - 8, sy - 300), (sx - 8, sy - 56)], fill=(90, 90, 100), width=5)
d.line([(sx + 96, sy - 300), (sx + 96, sy + 22)], fill=(90, 90, 100), width=5)
d.line([(sx - 128, sy - 44), (sx - 146, sy - 2), (sx - 100, sy + 22), (sx + 96, sy + 22)],
       fill=(90, 90, 100), width=5)
# stripes on the leg
for i, c in enumerate([(220, 70, 70), (245, 170, 60), (70, 140, 220)]):
    y0 = sy - 300 + i * 34
    d.rectangle([sx - 6, y0 + 8, sx + 94, y0 + 30], fill=c)
d.rectangle([sx - 8, sy - 308, sx + 96, sy - 292], fill=(90, 90, 100))  # cuff rim
# toe cap + heel patch
d.polygon([(sx - 128, sy - 44), (sx - 146, sy - 2), (sx - 100, sy + 22), (sx - 74, sy + 22), (sx - 84, sy - 50)], fill=(220, 70, 70))
d.polygon([(sx + 96, sy - 110), (sx + 44, sy - 58), (sx + 96, sy - 20)], fill=(245, 200, 90))
# defiant face on the leg: narrowed eyes staring left, flat mouth
for ex in (sx + 22, sx + 64):
    d.line([(ex - 16, sy - 196), (ex + 14, sy - 186)], fill=(40, 40, 48), width=9)  # slanted brow
    d.ellipse([ex - 8, sy - 184, ex + 8, sy - 164], fill=(40, 40, 48))
    d.ellipse([ex - 8, sy - 184, ex + 1, sy - 172], fill=(255, 255, 255))
d.line([(sx + 18, sy - 138), (sx + 70, sy - 144)], fill=(40, 40, 48), width=8)  # flat grim mouth
d.ellipse([sx + 2, sy - 168, sx + 26, sy - 146], fill=(245, 150, 140, 170))     # cheek
# tiny cowboy hat + red bandana knot
d.polygon([(sx - 42, sy - 306), (sx + 132, sy - 330), (sx + 116, sy - 300), (sx - 24, sy - 282)], fill=(120, 78, 44), outline=(88, 56, 30))
d.polygon([(sx + 2, sy - 312), (sx + 18, sy - 374), (sx + 80, sy - 380), (sx + 92, sy - 322)], fill=(140, 92, 52), outline=(88, 56, 30))
d.polygon([(sx - 2, sy - 262), (sx + 94, sy - 262), (sx + 46, sy - 214)], fill=(200, 52, 52))  # bandana
d.ellipse([sx + 34, sy - 272, sx + 58, sy - 250], fill=(170, 40, 40))
# trembling motion lines + sweat
for yy in (sy - 240, sy - 180, sy - 110):
    d.arc([sx + 104, yy - 26, sx + 160, yy + 26], 300, 60, fill=(90, 90, 100, 180), width=6)
d.polygon([(sx + 128, sy - 300), (sx + 144, sy - 264), (sx + 112, sy - 264)], fill=(120, 200, 240))
d.ellipse([sx + 112, sy - 278, sx + 144, sy - 250], fill=(120, 200, 240))

# --- standoff tension marks between them (no words) ---
for cx, cy in [(512, 640), (452, 700), (575, 700)]:
    for a in range(0, 360, 45):
        x1 = cx + 14 * math.cos(math.radians(a)); y1 = cy + 14 * math.sin(math.radians(a))
        x2 = cx + 30 * math.cos(math.radians(a)); y2 = cy + 30 * math.sin(math.radians(a))
        d.line([(x1, y1), (x2, y2)], fill=(230, 120, 50), width=7)

out_dir = "/output" if os.path.isdir("/output") else os.path.dirname(os.path.abspath(__file__))
out = os.path.join(out_dir, "entry.png")
img.save(out, "PNG", optimize=True)
print(out, os.path.getsize(out))
