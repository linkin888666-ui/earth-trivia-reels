"""地球冷知識訓練家：什麼是量子電腦？ 9:16 貼紙風動畫（無配音）
用法：python3 qc.py still 12.0 ...   輸出 still_12.0.png
      python3 qc.py video              輸出 qc_silent.mp4
"""
import math, random, subprocess, sys
import cairocffi as cairo

W, H, FPS, DUR = 1080, 1920, 30, 51.0
_scale = cairo.Context.scale
def _safe_scale(self, sx, sy=None):
    sy = sx if sy is None else sy
    f = lambda v: v if abs(v) > 1e-3 else (1e-3 if v >= 0 else -1e-3)
    _scale(self, f(sx), f(sy))
cairo.Context.scale = _safe_scale
FONT = "Noto Sans CJK TC"

def hexc(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2],16)/255, int(h[2:4],16)/255, int(h[4:6],16)/255, a)
BG1, BG2 = hexc('FFF4D6'), hexc('D9F0FF')
INK = hexc('2B2140'); WHITE = hexc('FFFFFF')
ORANGE = hexc('FF8A3D'); PINK = hexc('FF6FA5'); BLUE = hexc('3DA5FF'); GREEN = hexc('34C27A')
YELLOW = hexc('FFD23D'); PURPLE = hexc('8B6CFF'); RED = hexc('FF4D5E'); GREY = hexc('B9B4C7')
GOLD = hexc('F2B544'); BTC = hexc('F7931A'); ICE = hexc('BFEFFF')

def clamp(x, a=0, b=1): return max(a, min(b, x))
def prog(t, a, b): return clamp((t - a) / (b - a))
def ease_out(x): return 1 - (1 - x) ** 3
def ease_inout(x): return 3*x*x - 2*x*x*x
def pop(x):  # 彈出
    x = clamp(x)
    return 1 + 2.70158 * (x - 1) ** 3 + 1.70158 * (x - 1) ** 2 if x > 0 else 0

# ---------- 繪圖小工具 ----------
def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x+w-r, y+r, r, -math.pi/2, 0); c.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    c.arc(x+r, y+h-r, r, math.pi/2, math.pi); c.arc(x+r, y+r, r, math.pi, 1.5*math.pi)
    c.close_path()

def sticker(c, fill, outline=8, ink=4):
    """貼紙效果：白色粗外框＋深色細框＋填色"""
    p = c.copy_path()
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_source_rgba(*WHITE); c.set_line_width(outline*2 + ink*2); c.stroke_preserve()
    c.set_source_rgba(*INK); c.set_line_width(ink*2); c.stroke_preserve()
    c.set_source_rgba(*fill); c.fill()

def shadow(c, draw, dx=10, dy=12):
    c.save(); c.translate(dx, dy); draw(); c.set_source_rgba(0, 0, 0, 0.12); c.fill(); c.restore()

def text(c, s, x, y, size, color=INK, weight='black', align='center', outline=0, oc=WHITE):
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_BOLD if weight in ('black', 'bold') else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    ext = c.text_extents(s); adv = ext[4]
    if align == 'center': x0 = x - adv / 2
    elif align == 'right': x0 = x - adv
    else: x0 = x
    c.move_to(x0, y); c.text_path(s)
    if outline:
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_source_rgba(*oc); c.set_line_width(outline); c.stroke_preserve()
    c.set_source_rgba(*color); c.fill()
    return adv

def text_w(c, s, size):
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size); return c.text_extents(s)[4]

def wrap(c, s, size, maxw):
    """中文逐字、英文逐詞換行"""
    lines, cur = [], ''
    lat = all(ord(ch) < 0x2000 for ch in s)
    tokens = s.split(' ') if lat else list(s)
    sep = ' ' if lat else ''
    for tk in tokens:
        test = cur + (sep if cur else '') + tk
        if text_w(c, test, size) > maxw and cur:
            lines.append(cur); cur = tk
        else: cur = test
    if cur: lines.append(cur)
    return lines

# ---------- 小質（原創吉祥物：圓滾滾的小粒子） ----------
def mascot(c, x, y, s, t, mood='happy', look=0.0, scratch=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    bob = math.sin(t * 4) * 6
    c.translate(0, bob)
    # 軌道環
    c.save(); c.rotate(-0.35)
    c.scale(1, 0.32); c.arc(0, 0, 150, 0, 2*math.pi); c.restore()
    c.set_source_rgba(*PURPLE); c.set_line_width(10); c.stroke()
    # 身體
    c.arc(0, 0, 110, 0, 2*math.pi); sticker(c, ORANGE, 8, 4)
    # 腮紅
    for sx in (-60, 60):
        c.arc(sx, 30, 18, 0, 2*math.pi); c.set_source_rgba(*PINK[:3], 0.55); c.fill()
    # 眼睛
    for sx in (-38, 38):
        c.arc(sx + look*10, -15, 22, 0, 2*math.pi); c.set_source_rgba(*WHITE); c.fill()
        c.arc(sx + look*16, -12, 12, 0, 2*math.pi); c.set_source_rgba(*INK); c.fill()
        c.arc(sx + look*16 + 4, -17, 4, 0, 2*math.pi); c.set_source_rgba(*WHITE); c.fill()
    # 嘴
    c.set_source_rgba(*INK); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if mood == 'happy':
        c.arc(0, 22, 26, 0.2, math.pi - 0.2); c.stroke()
    elif mood == 'wow':
        c.arc(0, 38, 16, 0, 2*math.pi); c.fill()
    else:  # 疑惑
        c.move_to(-20, 40); c.curve_to(-5, 28, 5, 52, 22, 36); c.stroke()
    # 軌道上的小電子
    a = t * 3
    ex, ey = math.cos(a)*150, math.sin(a)*48
    ex, ey = ex*math.cos(-0.35) - ey*math.sin(-0.35), ex*math.sin(-0.35) + ey*math.cos(-0.35)
    c.arc(ex, ey, 16, 0, 2*math.pi); sticker(c, BLUE, 4, 3)
    # 抓頭的小手
    if scratch > 0:
        hy = -95 + math.sin(t * 18) * 10
        c.arc(80, hy, 26, 0, 2*math.pi); sticker(c, ORANGE, 5, 3)
    c.restore()

def qmark(c, x, y, size, a=1.0, color=PURPLE):
    c.save(); c.translate(x, y); c.scale(a, a)
    text(c, '?', 0, 0, size, color, outline=18); c.restore()

def coin(c, x, y, r, sx=1.0, face='0', col=GOLD):
    c.save(); c.translate(x, y); c.scale(max(abs(sx), 0.04), 1)
    c.arc(0, 0, r, 0, 2*math.pi); sticker(c, col, 6, 4)
    c.arc(0, 0, r*0.72, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(8); c.stroke()
    if abs(sx) > 0.3:
        text(c, face, 0, r*0.36, r*1.0, INK)
    c.restore()

def padlock(c, x, y, s, open_=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.translate(0, -open_ * 40)
    c.arc(0, -60, 70, math.pi, 2*math.pi); c.line_to(70, 0); c.line_to(40, 0); c.line_to(40, -60)
    c.arc_negative(0, -60, 40, 0, math.pi); c.line_to(-40, 0); c.line_to(-70, 0); c.close_path()
    sticker(c, GREY, 6, 4); c.restore()
    rrect(c, -110, -10, 220, 170, 30); sticker(c, BTC, 8, 4)
    for bx in (-14, 14):
        c.move_to(bx, -2); c.line_to(bx, 150); c.set_source_rgba(*WHITE); c.set_line_width(10); c.stroke()
    text(c, 'B', 0, 118, 120, WHITE)
    c.restore()

# ---------- 劇本（秒數、中文、英文） ----------
SUBS = [
    (0.0, 5.0, '上次說：量子電腦可能打開比特幣的鎖', 'Last time: quantum computers might open Bitcoin\'s lock'),
    (5.0, 10.0, '那量子電腦到底是什麼？', 'So what is a quantum computer?'),
    (10.0, 16.5, '一般電腦用「位元」，每個不是 0 就是 1', 'Normal computers use bits: each one is 0 or 1'),
    (16.5, 23.0, '量子位元像旋轉中的硬幣，可以同時是 0 和 1', 'A qubit is like a spinning coin: 0 and 1 at once'),
    (23.0, 30.0, '遇到某些特別的難題，它能一次處理很多種可能', 'For some special problems, it can handle many possibilities at once'),
    (30.0, 36.5, '但它超級嬌貴，要冷到接近絕對零度', 'But it\'s fragile and must be kept near absolute zero'),
    (36.5, 42.0, '一點點干擾，計算就會出錯', 'A tiny disturbance can ruin the calculation'),
    (42.0, 47.5, '所以它還在研發中，現在還破解不了比特幣', 'It\'s still being developed and can\'t break Bitcoin yet'),
    (47.5, 51.0, '今日單字：qubit 量子位元', 'Word of the day: qubit'),
]

def background(c, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *BG1); g.add_color_stop_rgba(1, *BG2)
    c.set_source(g); c.paint()
    # 漂浮的小點點
    rnd = random.Random(7)
    for i in range(26):
        px = rnd.uniform(0, W); py = (rnd.uniform(0, H) - t * rnd.uniform(10, 30)) % H
        r = rnd.uniform(6, 16)
        c.arc(px, py, r, 0, 2*math.pi)
        col = rnd.choice([ORANGE, PINK, BLUE, GREEN, PURPLE])
        c.set_source_rgba(*col[:3], 0.18); c.fill()

def title(c, t):
    p = pop(prog(t, 0, 0.6))
    c.save(); c.translate(W/2, 205); c.scale(p, p)
    rrect(c, -470, -150, 940, 245, 50); sticker(c, PURPLE, 10, 5)
    text(c, '量子電腦是什麼？', 0, -18, 112, WHITE)
    text(c, 'What is a quantum computer?', 0, 62, 50, YELLOW)
    c.restore()

def subtitle(c, t):
    for a, b, zh, en in SUBS:
        if a <= t < b:
            k = pop(prog(t, a, a + 0.35))
            zl = wrap(c, zh, 74, 920); el = wrap(c, en, 46, 920)
            h = len(zl) * 92 + len(el) * 60 + 70
            y0 = 1440
            c.save(); c.translate(W/2, y0 + h/2); c.scale(0.9 + 0.1*k, 0.9 + 0.1*k); c.translate(-W/2, -(y0 + h/2))
            rrect(c, 50, y0, W - 100, h, 40)
            c.set_source_rgba(*INK[:3], 0.88); c.fill()
            y = y0 + 95
            for ln in zl:
                text(c, ln, W/2, y, 74, WHITE); y += 92
            y -= 18
            for ln in el:
                text(c, ln, W/2, y, 46, YELLOW, weight='bold'); y += 60
            c.restore()

# ---------- 各場景（畫在 y 約 420–1480 的區域） ----------
CY = 950

def scene_lock(c, t):  # 0-5
    p = pop(prog(t, 0.2, 0.9))
    padlock(c, W/2, CY - 20, 1.5 * p, open_=0.0)
    for i, (dx, dy, d) in enumerate([(-300, -260, 0.8), (290, -230, 1.2), (300, 200, 1.6)]):
        q = pop(prog(t, d, d + 0.5))
        qmark(c, W/2 + dx, CY + dy + math.sin(t*3 + i)*10, 170, q)
    # 量子小光點繞鎖
    for i in range(3):
        a = t * 2 + i * 2.1
        x = W/2 + math.cos(a) * 330; y = CY + math.sin(a) * 130 + 40
        c.arc(x, y, 22, 0, 2*math.pi); sticker(c, BLUE, 5, 3)

def scene_think(c, t):  # 5-10
    lt = t - 5
    mascot(c, W/2, CY + 20, 1.7 * pop(prog(lt, 0, 0.6)), t, mood='huh', look=math.sin(t*2)*0.6, scratch=1)
    for i, (dx, dy, d) in enumerate([(-320, -280, 0.4), (330, -320, 0.8), (-340, 220, 1.2)]):
        qmark(c, W/2 + dx, CY + dy + math.sin(t*3 + i)*14, 150, pop(prog(lt, d, d + 0.5)))

def bulbs(c, t, lt, states, y, label=True):
    n = len(states); gap = 118; x0 = W/2 - gap*(n-1)/2
    for i, s in enumerate(states):
        q = pop(prog(lt, 0.15*i, 0.15*i + 0.5))
        if q <= 0: continue
        x = x0 + i*gap
        c.save(); c.translate(x, y); c.scale(q, q)
        if s:
            c.arc(0, 0, 70, 0, 2*math.pi); c.set_source_rgba(*YELLOW[:3], 0.35); c.fill()
        c.arc(0, 0, 46, 0, 2*math.pi); sticker(c, YELLOW if s else GREY, 5, 3)
        rrect(c, -22, 42, 44, 32, 8); sticker(c, hexc('8C8799'), 3, 3)
        if label:
            text(c, '1' if s else '0', 0, 160, 80, ORANGE if s else INK)
        c.restore()

def scene_bits(c, t):  # 10-16.5
    lt = t - 10
    k = int(lt * 1.5)
    rnd = random.Random(k)
    states = [rnd.random() > 0.5 for _ in range(8)] if lt > 2.2 else [1, 0, 1, 1, 0, 0, 1, 0]
    bulbs(c, t, lt, states, CY - 120)
    a = pop(prog(lt, 1.6, 2.2))
    c.save(); c.translate(W/2, CY + 250); c.scale(a, a)
    rrect(c, -330, -70, 660, 120, 40); sticker(c, WHITE, 6, 4)
    text(c, '亮 = 1　暗 = 0', 0, 18, 64, INK)
    c.restore()

def scene_coin(c, t):  # 16.5-23
    lt = t - 16.5
    a = pop(prog(lt, 0, 0.5)); b = pop(prog(lt, 1.6, 2.1))
    # 左：躺平的硬幣，非 0 即 1
    face = '0' if int(lt*0.8) % 2 == 0 else '1'
    coin(c, 290, CY - 60, 150*a, 1.0, face, GOLD)
    text(c, '一般位元', 290, CY + 190, 62, INK) if a > 0.5 else None
    text(c, '0 或 1', 290, CY + 270, 56, ORANGE) if a > 0.5 else None
    # 右：旋轉中的硬幣
    if b > 0:
        sx = math.cos(t * 9)
        c.save(); c.translate(790, CY - 60)
        for i in range(3):  # 殘影
            c.arc(0, 0, 175 + i*22 + (t*40 % 22), 0, 2*math.pi)
            c.set_source_rgba(*PURPLE[:3], 0.18 - i*0.05); c.set_line_width(6); c.stroke()
        c.restore()
        coin(c, 790, CY - 60, 150*b, sx, '0' if sx > 0 else '1', hexc('C9B8FF'))
        text(c, '量子位元', 790, CY + 190, 62, PURPLE)
        text(c, '0 和 1', 790, CY + 270, 56, ORANGE)
    # VS
    if b > 0.5:
        text(c, 'VS', W/2, CY - 30, 80, RED, outline=14)

MAZE = [
    "###########",
    "#.....#...#",
    "#.###.#.#.#",
    "#.#...#.#.#",
    "#.#.###.#.#",
    "#...#...#.#",
    "###.#.###.#",
    "#...#...#.#",
    "#.#####.#.#",
    "#.......#G#",
    "###########",
]
def maze_cells():
    return [(r, cc) for r, row in enumerate(MAZE) for cc, ch in enumerate(row) if ch != '#']
def bfs():
    from collections import deque
    start = (1, 1); dist = {start: 0}; q = deque([start])
    while q:
        r, cc = q.popleft()
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
            nr, nc = r+dr, cc+dc
            if MAZE[nr][nc] != '#' and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, cc)] + 1; q.append((nr, nc))
    return dist
DIST = bfs()

def draw_maze(c, ox, oy, cs):
    for r, row in enumerate(MAZE):
        for cc, ch in enumerate(row):
            if ch == '#':
                rrect(c, ox + cc*cs + 2, oy + r*cs + 2, cs - 4, cs - 4, 8)
                c.set_source_rgba(*PURPLE[:3], 0.85); c.fill()
    gr, gc = 9, 9
    star(c, ox + gc*cs + cs/2, oy + gr*cs + cs/2, cs*0.42)

def star(c, x, y, r):
    c.new_path()
    for i in range(10):
        a = -math.pi/2 + i*math.pi/5; rr = r if i % 2 == 0 else r*0.45
        c.line_to(x + math.cos(a)*rr, y + math.sin(a)*rr)
    c.close_path(); sticker(c, YELLOW, 3, 2)

def scene_maze(c, t):  # 23-30
    lt = t - 23
    cs = 78; ox = W/2 - cs*11/2; oy = CY - cs*11/2 - 20
    a = ease_out(prog(lt, 0, 0.5))
    c.save(); c.translate(W/2, CY); c.scale(a, a); c.translate(-W/2, -CY)
    rrect(c, ox - 20, oy - 20, cs*11 + 40, cs*11 + 40, 40); sticker(c, WHITE, 8, 4)
    draw_maze(c, ox, oy, cs)
    # 很多分身同時往外擴散（洪水式），示意「同時考慮很多可能」
    front = (lt - 0.8) * 4.0
    for (r, cc), d in DIST.items():
        if d <= front:
            k = clamp(front - d)
            al = 0.35 if d < front - 1 else 0.9
            c.arc(ox + cc*cs + cs/2, oy + r*cs + cs/2, cs*0.28*pop(k), 0, 2*math.pi)
            c.set_source_rgba(*ORANGE[:3], al); c.fill()
    if front >= DIST[(9, 9)]:
        q = pop(prog(lt, 0.8 + DIST[(9, 9)]/4.0, 1.3 + DIST[(9, 9)]/4.0))
        c.save(); c.translate(W/2, oy - 10); c.scale(q, q)
        rrect(c, -170, -60, 340, 100, 40); sticker(c, GREEN, 6, 4)
        text(c, '找到了！', 0, 20, 60, WHITE); c.restore()
    c.restore()

def chandelier(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, -420); c.line_to(0, -330); c.set_source_rgba(*INK); c.set_line_width(10); c.stroke()
    tiers = [(-330, 230), (-180, 190), (-30, 150), (110, 110)]
    for i, (ty, w) in enumerate(tiers):
        rrect(c, -w, ty, 2*w, 46, 20); sticker(c, GOLD, 5, 3)
        if i < 3:
            for k in range(5):
                xx = -w*0.8 + k * w*0.4
                c.move_to(xx, ty + 46); c.line_to(xx*0.75, tiers[i+1][0])
                c.set_source_rgba(*hexc('C98A1E')); c.set_line_width(9); c.stroke()
    rrect(c, -50, 156, 100, 70, 16); sticker(c, hexc('8C8799'), 4, 3)
    c.restore()

def scene_cold(c, t):  # 30-36.5
    lt = t - 30
    a = pop(prog(lt, 0, 0.6))
    chandelier(c, W/2 - 90, CY + 40, 1.05*a, t)
    # 冷氣
    rnd = random.Random(3)
    for i in range(18):
        ph = (lt * 0.6 + rnd.random()) % 1
        x = W/2 - 90 + rnd.uniform(-260, 260); y = CY + 300 + ph * 160
        c.arc(x, y, 30 + ph*40, 0, 2*math.pi); c.set_source_rgba(*ICE[:3], 0.45*(1-ph)*a); c.fill()
    # 溫度計
    b = pop(prog(lt, 1.0, 1.6))
    if b > 0:
        c.save(); c.translate(870, CY - 40); c.scale(b, b)
        rrect(c, -38, -280, 76, 420, 38); sticker(c, WHITE, 6, 4)
        lvl = 1 - ease_inout(prog(lt, 1.4, 3.4)) * 0.92
        rrect(c, -18, 120 - 360*lvl, 36, 360*lvl + 20, 18); c.set_source_rgba(*BLUE); c.fill()
        c.arc(0, 160, 62, 0, 2*math.pi); sticker(c, BLUE, 5, 4)
        c.restore()
        if lt > 3.0:
            q = pop(prog(lt, 3.0, 3.5))
            c.save(); c.translate(860, CY + 270); c.scale(q, q)
            rrect(c, -165, -62, 330, 100, 34); sticker(c, BLUE, 6, 4)
            text(c, '約 −273°C', 0, 12, 58, WHITE); c.restore()
    for i in range(4):  # 雪花點綴
        x = 150 + i*60; y = 560 + ((lt*80 + i*170) % 700)
        star(c, x, y, 16)

def scene_noise(c, t):  # 36.5-42
    lt = t - 36.5
    fall = ease_out(prog(lt, 1.4, 2.4))
    sx = math.cos(t*9) * (1 - fall) + (1.0 * fall)
    # 硬幣往旁邊倒下（用壓扁與位移示意）
    cx = W/2 + 40*fall; cy = CY - 40 + 60*fall
    c.save(); c.translate(cx, cy); c.rotate(0.25*fall); c.translate(-cx, -cy)
    coin(c, cx, cy, 170, sx if fall < 0.99 else 1.0, '0' if (sx > 0 or fall > 0.9) else '1', hexc('C9B8FF'))
    c.restore()
    # 風
    for i in range(4):
        ph = (lt * 1.3 + i * 0.25) % 1
        if lt < 0.6: break
        x = 80 + ph * 520; y = CY - 190 + i*90
        c.move_to(x, y); c.curve_to(x + 60, y - 30, x + 120, y + 30, x + 180, y)
        c.set_source_rgba(*BLUE[:3], 0.7*(1-ph)); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if lt > 2.4:
        q = pop(prog(lt, 2.4, 2.9))
        c.save(); c.translate(W/2, CY + 280); c.scale(q, q); c.rotate(-0.06)
        rrect(c, -230, -75, 460, 130, 36); sticker(c, RED, 8, 4)
        text(c, '出錯了！', 0, 22, 78, WHITE); c.restore()
        mascot(c, 190, CY + 330, 0.55, t, mood='wow')

def scene_dev(c, t):  # 42-47.5
    lt = t - 42
    padlock(c, W/2, CY - 120, 1.2 * pop(prog(lt, 0, 0.5)))
    a = pop(prog(lt, 0.6, 1.1))
    c.save(); c.translate(W/2, CY + 240); c.scale(a, a)
    rrect(c, -400, -50, 800, 100, 50); sticker(c, WHITE, 6, 4)
    pv = 0.18 + 0.12 * ease_inout(prog(lt, 1.0, 4.0))
    rrect(c, -390, -40, 780 * pv, 80, 40); c.set_source_rgba(*GREEN); c.fill()
    # 斜紋
    c.save(); rrect(c, -390, -40, 780*pv, 80, 40); c.clip()
    for k in range(-10, 30):
        x = -390 + k*40 + (t*60 % 40)
        c.move_to(x, -40); c.line_to(x + 30, -40); c.line_to(x, 40); c.line_to(x - 30, 40); c.close_path()
        c.set_source_rgba(1, 1, 1, 0.25); c.fill()
    c.restore()
    text(c, '研發中…', 0, -80, 66, INK)
    c.restore()
    if lt > 1.5:
        mascot(c, 860, CY - 330, 0.6, t, mood='happy')

def scene_word(c, t):  # 47.5-51
    lt = t - 47.5
    a = pop(prog(lt, 0, 0.6))
    c.save(); c.translate(W/2, CY - 60); c.scale(a, a); c.rotate(-0.03)
    rrect(c, -400, -280, 800, 520, 50); sticker(c, WHITE, 10, 5)
    rrect(c, -400, -280, 800, 120, 50); c.set_source_rgba(*PURPLE); c.fill()
    rrect(c, -400, -220, 800, 60, 0); c.set_source_rgba(*PURPLE); c.fill()
    text(c, '今日單字 Word of the day', 0, -195, 52, WHITE)
    text(c, 'qubit', 0, 0, 170, ORANGE, outline=0)
    text(c, '量子位元', 0, 130, 90, INK)
    text(c, 'quantum + bit', 0, 205, 46, hexc('8C8799'), weight='bold')
    c.restore()
    mascot(c, 210, CY + 330, 0.6 * pop(prog(lt, 0.3, 0.9)), t, mood='happy')
    text(c, '影片為簡化說明', W - 70, CY + 380, 40, hexc('6E6880'), weight='bold', align='right')

SCENES = [(0, 5, scene_lock), (5, 10, scene_think), (10, 16.5, scene_bits), (16.5, 23, scene_coin),
          (23, 30, scene_maze), (30, 36.5, scene_cold), (36.5, 42, scene_noise),
          (42, 47.5, scene_dev), (47.5, 51.1, scene_word)]

def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    background(c, t)
    for a, b, fn in SCENES:
        if a <= t < b:
            # 轉場：最後 0.25 秒淡出
            out = prog(t, b - 0.25, b)
            c.push_group(); fn(c, t); c.pop_group_to_source(); c.paint_with_alpha(1 - out if b < 51 else 1)
    title(c, t)
    subtitle(c, t)
    # 頻道名
    text(c, '地球冷知識訓練家', W/2, H - 40, 36, hexc('6E6880'), weight='bold')
    return surf

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        for s in sys.argv[2:]:
            frame(float(s)).write_to_png(f'still_{s}.png')
    else:
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra',
                              '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast',
                              '-crf', '20', '-pix_fmt', 'yuv420p', 'qc_silent.mp4'], stdin=subprocess.PIPE)
        for i in range(int(DUR * FPS)):
            p.stdin.write(bytes(frame(i / FPS).get_data()))
        p.stdin.close(); p.wait(); print('done')
