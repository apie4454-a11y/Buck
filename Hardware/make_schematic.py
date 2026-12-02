"""Generate SVG schematic of the low-side buck converter (Arduino + IR2110 + IRFZ44N)."""
import sys

W, H = 1820, 1190
RAIL = 140
INK = "#1a1a1a"
ACC = "#0b5cad"   # component labels
WARN = "#c0392b"
out = []


def add(s):
    out.append(s)


def line(x1, y1, x2, y2, w=2.2, c=INK):
    add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>')


def poly(pts, w=2.2, c=INK, close=False):
    p = " ".join(f"{x},{y}" for x, y in pts)
    tag = "polygon" if close else "polyline"
    add(f'<{tag} points="{p}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')


def dot(x, y):
    add(f'<circle cx="{x}" cy="{y}" r="5" fill="{INK}"/>')


def text(x, y, s, size=17, anchor="start", weight="normal", fill=INK, italic=False):
    st = ' font-style="italic"' if italic else ""
    add(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{fill}"{st}>{s}</text>')


def label(x, y, name, value, anchor="start", sub=None):
    text(x, y, name, 18, anchor, "bold", ACC)
    text(x, y + 21, value, 16, anchor, "normal", INK)
    if sub:
        text(x, y + 40, sub, 14, anchor, "normal", "#555", italic=True)


def ground(x, y):
    line(x, y, x, y + 16)
    line(x - 16, y + 16, x + 16, y + 16)
    line(x - 10, y + 22, x + 10, y + 22)
    line(x - 4, y + 28, x + 4, y + 28)


def res_v(x, y1, y2, bl=70):
    m = (y1 + y2) / 2
    line(x, y1, x, m - bl / 2)
    line(x, m + bl / 2, x, y2)
    add(f'<rect x="{x-12}" y="{m-bl/2}" width="24" height="{bl}" fill="white" stroke="{INK}" stroke-width="2.2"/>')


def res_h(x1, x2, y, bl=70):
    m = (x1 + x2) / 2
    line(x1, y, m - bl / 2, y)
    line(m + bl / 2, y, x2, y)
    add(f'<rect x="{m-bl/2}" y="{y-12}" width="{bl}" height="24" fill="white" stroke="{INK}" stroke-width="2.2"/>')


def cap_v(x, y1, y2, ym=None, polar=False):
    m = ym if ym is not None else (y1 + y2) / 2
    line(x, y1, x, m - 6)
    line(x - 22, m - 6, x + 22, m - 6, w=3)
    if polar:
        add(f'<path d="M {x-22} {m+10} Q {x} {m+2} {x+22} {m+10}" fill="none" stroke="{INK}" stroke-width="3"/>')
        line(x, m + 6, x, y2)
        text(x - 30, m - 12, "+", 20, "middle", "bold")
    else:
        line(x - 22, m + 6, x + 22, m + 6, w=3)
        line(x, m + 6, x, y2)


def inductor_h(x1, x2, y, n=4):
    bw = (x2 - x1) / n
    d = f"M {x1} {y} "
    for i in range(n):
        d += f"a {bw/2} {bw/2} 0 0 1 {bw} 0 "
    add(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2.4"/>')


def diode_up(x, ytip, ybase):
    # anode at bottom (ybase), cathode bar at top (ytip)
    poly([(x - 18, ybase), (x + 18, ybase), (x, ytip)], close=True)
    line(x - 18, ytip, x + 18, ytip, w=3)


def arrow(x1, y1, x2, y2, c=INK, w=2.2):
    import math
    line(x1, y1, x2, y2, w, c)
    a = math.atan2(y2 - y1, x2 - x1)
    l = 12
    p1 = (x2 - l * math.cos(a - 0.4), y2 - l * math.sin(a - 0.4))
    p2 = (x2 - l * math.cos(a + 0.4), y2 - l * math.sin(a + 0.4))
    add(f'<polygon points="{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{c}"/>')


# ---------------------------------------------------------------- header
add(f'<rect x="0" y="0" width="{W}" height="{H}" fill="white"/>')
text(40, 52, "Low-side buck converter: Arduino Uno PWM + IR2110 gate driver", 28, weight="bold")
text(40, 86, "V_in = 12 V  ·  V_out ≈ 5 V  ·  f_sw = 200 kHz  ·  D ≈ 43 %  ·  R_load = 11.2 Ω (≈ 0.45 A)", 19, fill="#333")

# ================================================================ POWER STAGE (top, left -> right)
SX, CINX, QX, COX, RLX, TX = 200, 370, 1100, 1400, 1560, 1700
SW = 380            # switch-node / Vout- level

line(SX, RAIL, TX, RAIL, w=2.6)
text(560, RAIL - 12, "+12 V", 18, weight="bold")

# 12 V supply
line(SX, RAIL, SX, 300)
add(f'<circle cx="{SX}" cy="330" r="30" fill="white" stroke="{INK}" stroke-width="2.4"/>')
text(SX, 324, "+", 20, "middle", "bold"); text(SX, 350, "−", 20, "middle", "bold")
line(SX, 360, SX, 420); ground(SX, 420)
text(SX - 44, 326, "12 V", 18, "end", "bold")
text(SX - 44, 346, "DC supply", 15, "end", fill="#555")

# input capacitor
dot(CINX, RAIL)
cap_v(CINX, RAIL, 420, ym=300, polar=True); ground(CINX, 420)
label(CINX + 32, 292, "C_in", "100 µF 50 V")

# freewheeling diode: anode on SW, cathode on +12 V
dot(QX, RAIL)
line(QX, RAIL, QX, 235)
diode_up(QX, 235, 275)
line(QX, 275, QX, SW)
dot(QX, SW)
label(QX + 26, 248, "D1", "1N5822", sub="Schottky 40 V 3 A")
text(QX - 14, SW - 10, "SW", 16, "end", "bold", ACC)

# inductor SW -> Vout-
line(QX, SW, 1180, SW)
inductor_h(1180, 1290, SW)
line(1290, SW, TX, SW)
dot(COX, SW)
label(1235, SW + 50, "L1", "110 µH", "middle", "(WE 7447021, 2.5 A)")

# output capacitor and load between +12 V and Vout-
dot(COX, RAIL)
cap_v(COX, RAIL, SW, ym=262, polar=True)
label(COX + 32, 254, "C_out", "47 µF 16 V")
dot(RLX, RAIL); dot(RLX, SW)
res_v(RLX, RAIL, 262, bl=56)
res_v(RLX, 262, SW, bl=56)
label(RLX + 26, 196, "R_L1", "5.6 Ω 3 W")
label(RLX + 26, 316, "R_L2", "5.6 Ω 3 W")

# output terminals
for y in (RAIL, SW):
    add(f'<circle cx="{TX}" cy="{y}" r="7" fill="white" stroke="{INK}" stroke-width="2.4"/>')
text(TX + 16, RAIL + 6, "V_out+", 18, weight="bold", fill=ACC)
text(TX + 16, SW + 6, "V_out−", 18, weight="bold", fill=ACC)

# MOSFET (drain from SW, source to GND)
GY = 700
line(QX, SW, QX, GY - 27)
line(QX - 35, GY - 30, QX - 35, GY + 30, w=3)                     # gate plate
for a, b in [(GY - 37, GY - 17), (GY - 10, GY + 10), (GY + 17, GY + 37)]:
    line(QX - 22, a, QX - 22, b, w=3)                             # channel
line(QX - 22, GY - 27, QX, GY - 27)                               # drain stub
line(QX - 22, GY + 27, QX, GY + 27); line(QX, GY, QX, 780)        # source + body tie
arrow(QX, GY, QX - 19, GY)
ground(QX, 780)
text(QX - 48, GY - 10, "G", 13, "end", fill="#555")
text(QX + 8, GY - 34, "D", 13, fill="#555")
text(QX + 8, GY + 46, "S", 13, fill="#555")
label(QX + 26, GY - 4, "Q1", "IRFZ44N", sub="N-MOSFET 55 V")

# ================================================================ CONTROL (bottom)
# IR2110
IX1, IX2, IY1, IY2 = 640, 880, 600, 1030
add(f'<rect x="{IX1}" y="{IY1}" width="{IX2-IX1}" height="{IY2-IY1}" rx="6" fill="#fbf6ea" stroke="{INK}" stroke-width="2.4"/>')
text((IX1 + IX2) / 2, 870, "IR2110", 24, "middle", "bold")
text((IX1 + IX2) / 2, 894, "gate driver", 15, "middle", fill="#555")
text((IX1 + IX2) / 2, 914, "(low side only)", 15, "middle", fill="#555")
for y, nm in [(700, "12  LIN"), (820, "9  VDD"), (900, "10  HIN"), (970, "11  SD")]:
    text(IX1 + 10, y + 6, nm, 16)
for x, nm, pn in [(700, "VCC", "3"), (820, "VB", "6")]:
    text(x, IY1 + 24, nm, 15, "middle"); text(x, IY1 + 42, pn, 13, "middle", fill="#555")
for x, nm, pn in [(680, "VSS", "13"), (760, "VS", "5"), (840, "COM", "2")]:
    text(x, IY2 - 10, nm, 15, "middle"); text(x, IY2 - 28, pn, 13, "middle", fill="#555")
text(IX2 - 10, GY + 6, "LO  1", 16, "end")
text(IX2 - 10, 786, "HO  7", 16, "end")

# driver supply
line(700, IY1, 700, RAIL); dot(700, RAIL)
line(820, IY1, 820, RAIL); dot(820, RAIL)
dot(700, 500)
line(700, 500, 600, 500)
cap_v(600, 500, 550); ground(600, 550)
text(572, 526, "C2", 16, "end", "bold", ACC); text(572, 545, "100 nF", 14, "end")
for x in (680, 760, 840):
    line(x, IY2, x, IY2 + 30); ground(x, IY2 + 30)
line(IX2, 780, IX2 + 30, 780)
line(IX2 + 24, 774, IX2 + 36, 786, c="#c0392b"); line(IX2 + 24, 786, IX2 + 36, 774, c="#c0392b")
text(IX2 + 44, 786, "n.c.", 14, fill="#c0392b")

# gate network
line(IX2, GY, 920, GY)
res_h(920, 1010, GY, bl=60)
label(965, GY - 46, "R_G", "9 Ω", "middle")
text(965, GY + 36, "(2 × 18 Ω ∥)", 14, "middle", fill="#555", italic=True)
line(1010, GY, QX - 35, GY)
dot(1035, GY)
res_v(1035, GY, 860, bl=70); ground(1035, 860)
label(1016, 820, "R_GS", "9.4 kΩ", "end", "(2 × 4.7 kΩ)")

# Arduino
AX1, AX2, AY1, AY2 = 120, 340, 560, 1060
add(f'<rect x="{AX1}" y="{AY1}" width="{AX2-AX1}" height="{AY2-AY1}" rx="10" fill="#eef4fb" stroke="{INK}" stroke-width="2.4"/>')
text((AX1 + AX2) / 2, AY1 + 38, "Arduino Uno", 22, "middle", "bold")
text((AX1 + AX2) / 2, AY1 + 60, "ATmega328P", 15, "middle", fill="#555")
text((AX1 + AX2) / 2, AY1 + 86, "Timer1 fast PWM", 14, "middle", fill="#555")
text((AX1 + AX2) / 2, AY1 + 105, "200 kHz, duty 5–95 %", 14, "middle", fill="#555")
for y, nm in [(700, "D9 (OC1A)"), (820, "5V"), (940, "A0"), (1010, "GND")]:
    text(AX2 - 12, y + 6, nm, 17, "end", "bold")
text(AX1 + 14, AY2 - 14, "(USB powered)", 14, fill="#555")

line(AX2, 700, IX1, 700)                       # D9 -> LIN
line(AX2, 820, IX1, 820)                       # 5V -> VDD
dot(450, 820); dot(560, 820)
cap_v(560, 820, 870); ground(560, 870)         # C3
text(532, 846, "C3", 16, "end", "bold", ACC); text(532, 865, "100 nF", 14, "end")
line(IX1, 900, 608, 900); ground(608, 900)     # HIN
line(IX1, 970, 608, 970); ground(608, 970)     # SD

# pot: ends on 5V and GND, wiper -> A0
line(450, 820, 450, 895)
add(f'<rect x="438" y="895" width="24" height="90" fill="white" stroke="{INK}" stroke-width="2.2"/>')
line(450, 985, 450, 1050); ground(450, 1050)
line(AX2, 940, 400, 940)
arrow(400, 940, 436, 940)
dot(AX2 + 1, 940)
text(475, 925, "RV1", 16, weight="bold", fill=ACC)
text(475, 944, "100 kΩ pot", 14)
text(475, 962, "wiper → A0", 14, fill="#555")
line(AX2, 1010, 372, 1010); ground(372, 1010)  # Arduino GND

# ================================================================ notes
NY = 1120
add(f'<rect x="40" y="{NY-30}" width="{W-80}" height="84" rx="8" fill="#f6f6f6" stroke="#ccc"/>')
ground(66, NY - 18)
text(95, NY, "All ground symbols are ONE common GND: 12 V supply −, C_in −, MOSFET source, IR2110 pins 2, 5, 10, 11, 13, Arduino GND.", 16)
text(95, NY + 26, "Load and C_out sit between +12 V and V_out− (low-side buck), so the output does not share GND. IR2110 pins 4, 7, 8, 14 not connected.", 16)

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
       f'font-family="Segoe UI, Arial, sans-serif">\n' + "\n".join(out) + "\n</svg>\n")
open(sys.argv[1], "w", encoding="utf-8").write(svg)
print("written", sys.argv[1])
