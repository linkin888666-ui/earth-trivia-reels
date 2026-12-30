"""地球冷知識訓練家：全世界誰最先跨年？（約 52 秒，無配音）
渲染：cd episodes/2026-12-30-first-new-year
      manim -qh first_new_year.py FirstNewYear   # 1080x1920 正式輸出
配樂：python3 ../../music.py 52.5 moon
結構：一張世界地圖＋一個台灣時鐘從頭走到尾，不是「問題→原理→單字卡」。
地圖：world.json 由 Natural Earth 1:110m 陸地資料（公有領域）簡化而成，沒有畫國界。
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'manim_kit'))
from trivia_style import *

SEA, LAND, NIGHT = '#5B8FE0', '#D9EDB9', '#2A2466'
SY = STAGE[1]
WORLD = json.load(open(os.path.join(HERE, 'world.json')))
KX, KY, MAP_Y = 8.5 / 376, 8.5 / 376 * 1.25, SY + 0.35

# 地點：(經度, 緯度)；時間是台灣時間，從 12/31 00:00 起算的小時
SPOTS = {
    'kir': (-157.4, 1.9), 'nz': (174.8, -36.9), 'syd': (151.2, -33.9), 'tyo': (139.7, 35.7), 'tw': (121.0, 23.7),
    'lon': (-0.1, 51.5), 'ny': (-74.0, 40.7), 'baker': (-176.5, 0.2),
}


def P(x, y):
    """圖解區座標：(0, 0) 是圖解區中心。"""
    return np.array([x, SY + y, 0.0])


def geo(lon, lat):
    """經緯度轉畫面座標（太平洋在中間偏右，左緣西經 26 度）。"""
    x = lon + 360 if lon < -26 else lon
    return np.array([(x - 162) * KX, MAP_Y + (lat - 12) * KY, 0])


def world_map():
    g = VGroup(card(8.7, 4.35, SEA, 0.3).move_to([0, MAP_Y, 0]))
    for ring in WORLD:
        g.add(Polygon(*[np.array([(x - 162) * KX, MAP_Y + (y - 12) * KY, 0]) for x, y in ring]).set_fill(LAND, 1).set_stroke(width=0))
    return g


def spot(name, on=False):
    return Star(5, outer_radius=0.2, inner_radius=0.09).set_fill(YELLOW if on else GREY, 1).set_stroke(INK, 3).move_to(geo(*SPOTS[name]))


def firework(p, r=0.8, cols=(YELLOW, PINK, WHITE), n=12):
    g = VGroup()
    for i in range(n):
        d = np.array([np.cos(TAU * i / n), np.sin(TAU * i / n), 0])
        k = 1 if i % 2 else 0.72
        g.add(Line(p + d * r * 0.35 * k, p + d * r * k).set_stroke(cols[i % len(cols)], 8), Dot(p + d * r * k * 1.12, radius=0.06, color=cols[i % len(cols)]))
    return g


def clock_face(h):
    """台灣時間的大時鐘牌，h 是從 12/31 00:00 起算的小時。"""
    m = int(round(h * 60))
    day, hm = ('12/31' if m < 1440 else '1/1'), '%02d:%02d' % (m // 60 % 24, m % 60)
    bg = card(6.4, 1.5, NIGHT, 0.3)
    a = VGroup(zh('台灣時間', 32, '#CFC8FF'), zh(day, 44, WHITE)).arrange(DOWN, buff=0.1).move_to(LEFT * 1.75)
    b = Text(hm, font='Noto Sans Mono CJK TC', font_size=88, color=YELLOW, weight=BOLD).move_to(RIGHT * 1.15)
    return VGroup(bg, a, b).move_to(P(0, 3.45))


def tag(name, text, col, off, size=36):
    p = geo(*SPOTS[name])
    t = pill(text, col, size).move_to(p + np.array([off[0], off[1], 0]))
    t.set_x(np.clip(t.get_x(), -4.2 + t.width / 2, 4.2 - t.width / 2))
    return t


def info(big, small, col):
    """地圖下方的說明牌。"""
    bg = card(8.2, 1.75, col, 0.3)
    t = VGroup(fit(zh(big, 56, WHITE), 7.6), fit(zh(small, 36, WHITE), 7.6)).arrange(DOWN, buff=0.16).move_to(bg)
    return VGroup(bg, t).move_to(P(0, -3.15))


def day_card(d, note, col):
    bg = card(2.5, 3.2, WHITE, 0.25)
    top = RoundedRectangle(corner_radius=0.2, width=2.3, height=0.75).set_fill(col, 1).set_stroke(INK, 3).move_to(UP * 1.1)
    return VGroup(bg, top, zh(note, 34, WHITE).move_to(top), zh(d, 62, INK).move_to(DOWN * 0.35))


class FirstNewYear(EpisodeScene):
    TITLE_ZH = '全世界誰最先跨年？'
    TITLE_EN = 'Who gets New Year first?'
    SKY = ('#332B78', '#F6DDF2')
    SPECKLE = 30

    def build(self):
        self.h = ValueTracker(18)
        self.map = world_map()
        self.stars = {k: spot(k, k == 'kir') for k in SPOTS}
        self.clock = clock_face(18)
        self.clock_h = 18
        self.a_open()
        self.b_race()
        self.c_last()
        self.d_line()
        self.e_gone()
        self.f_loop()

    def swap_info(self, new, *more, t=0.3):
        self.play(FadeOut(self.box, run_time=0.15), FadeIn(new), *more, run_time=t)
        self.box = new

    def run_clock(self, to, t):
        """時鐘快轉到 to 點，每 10 分鐘跳一格。"""
        h0, steps = self.clock_h, max(2, int(t * 12))
        for i in range(1, steps + 1):
            h = h0 + (to - h0) * i / steps
            new = clock_face(round(h * 6) / 6 if i < steps else to)
            self.remove(self.clock); self.add(new); self.clock = new
            self.wait(t / steps)
        self.clock_h = to

    def arrive(self, name, text, col, off, r=0.75):
        """某地到了午夜：星星亮起、放煙火、貼上地名。"""
        self.remove(self.stars[name])
        self.stars[name] = spot(name, True)
        f, l = firework(geo(*SPOTS[name]), r), tag(name, text, col, off)
        self.add(self.stars[name])
        self.play(FadeIn(f, scale=0.2), FadeIn(l, scale=1.3), run_time=0.35)
        self.play(FadeOut(f, scale=1.25), run_time=0.35)
        return l

    # 1. 0-9.5 直接給答案：台灣才傍晚，那邊已經新年
    def a_open(self):
        p = geo(*SPOTS['kir'])
        f = firework(p, 1.0)
        self.box = info('新年快樂！', '這裡已經是 2027 年 1 月 1 日', RED)
        self.say('台灣才傍晚 6 點，\n這裡已經跨年了！', "It's 6 PM in Taiwan. Here, it's already 2027!", self.map, *self.stars.values(), self.clock, self.box, f)
        for r in (1.35, 0.9, 1.4):
            g = firework(p, r, (PINK, YELLOW, WHITE) if r > 1 else (WHITE, YELLOW, PINK))
            self.play(FadeOut(f, scale=1.2), FadeIn(g, scale=0.3), run_time=0.55)
            f = g
        self.play(Indicate(self.box, color=None, scale_factor=1.05), run_time=0.8)
        self.play(FadeOut(f), run_time=0.3)
        self.until(5)
        self.say('第一名是太平洋上的\n吉里巴斯聖誕島！', 'First: Kiritimati, in Kiribati')
        self.lab = {'kir': tag('kir', '聖誕島', RED, (0.75, -0.48))}
        self.swap_info(info('第 1 名　聖誕島', '比台灣早 6 小時', RED), FadeIn(self.lab['kir'], scale=1.3))
        g = firework(p, 1.0)
        self.play(FadeIn(g, scale=0.2), run_time=0.5)
        self.play(FadeOut(g, scale=1.2), run_time=0.5)
        self.until(9.2)

    # 2. 9.2-20 時鐘快轉，一路跨到台灣
    def b_race(self):
        self.say('然後新年一路往西跑：\n紐西蘭、雪梨、東京…', 'Then it runs west: NZ, Sydney, Tokyo...')
        for name, h, text, off, sm in [('nz', 19, '紐西蘭', (0.75, -0.5), '台灣晚上 7 點'), ('syd', 21, '雪梨', (-0.8, -0.45), '台灣晚上 9 點'), ('tyo', 23, '東京', (0.55, 0.5), '台灣晚上 11 點')]:
            self.run_clock(h, 0.75)
            self.remove(self.box)
            self.box = info(text + '跨年！', sm, BLUE)
            self.add(self.box)
            self.lab[name] = self.arrive(name, text, BLUE, off)
            self.wait(0.25)
        self.until(15.3)
        self.say('半夜 12 點，\n終於輪到台灣！', "Midnight: finally Taiwan's turn!")
        self.run_clock(24, 0.6)
        self.remove(self.box)
        self.box = info('台灣跨年！', '已經比聖誕島晚了 6 小時', ORANGE)
        self.add(self.box)
        self.lab['tw'] = self.arrive('tw', '台灣', ORANGE, (-0.75, -0.35), 1.2)
        for r in (0.9, 1.3):
            f = firework(geo(*SPOTS['tw']), r)
            self.play(FadeIn(f, scale=0.2), run_time=0.4)
            self.play(FadeOut(f, scale=1.2), run_time=0.35)
        self.until(20)

    # 3. 20-31 其他地方，最後一名
    def c_last(self):
        old = VGroup(*[self.lab.pop(k) for k in ('nz', 'syd', 'tyo', 'tw')])
        self.leaving = old           # 前一段的地名先收掉，地圖才不會擠
        self.say('等你睡醒，才輪到倫敦；\n吃完午餐，才輪到紐約！', 'London: your morning. New York: 1 PM!')
        for name, h, text, off, sm in [('lon', 32, '倫敦', (0.2, -0.5), '台灣早上 8 點'), ('ny', 37, '紐約', (-0.2, -0.5), '台灣下午 1 點')]:
            self.run_clock(h, 0.85)
            self.remove(self.box)
            self.box = info(text + '跨年！', sm, BLUE)
            self.add(self.box)
            self.lab[name] = self.arrive(name, text, BLUE, off)
            self.wait(0.4)
        self.until(25.3)
        self.say('最後一名是貝克島，\n比第一名晚了 26 小時！', 'Last: Baker Island, 26 hours after the first')
        self.run_clock(44, 0.9)
        self.remove(self.box)
        self.box = info('最後 1 名　貝克島', '無人島；有人住的最後是美屬薩摩亞', PURPLE)
        self.add(self.box)
        self.lab['baker'] = self.arrive('baker', '貝克島', PURPLE, (-0.75, 0.5))
        self.until(28.6)
        a, b = geo(*SPOTS['baker']), geo(*SPOTS['kir'])
        ring = Ellipse(width=1.3, height=0.75).set_stroke(RED, 9).move_to((a + b) / 2)
        self.play(Create(ring), run_time=0.45)
        self.swap_info(info('咦？它們明明很近！', '兩座島只隔約 2100 公里', RED))
        self.play(Indicate(ring, color=None, scale_factor=1.2), run_time=0.7)
        self.until(31.5)
        self.clear_stage(self.map, *self.stars.values(), *self.lab.values(), self.clock, self.box, ring)

    # 4. 31.5-41 換日線
    def d_line(self):
        cy = SY + 0.5
        sea = card(8.6, 6.6, SEA, 0.3).move_to([0, cy, 0])
        line0 = [(0, 3.2), (0, 1.6), (0, 1.0), (0, 0), (0, -1.0), (0, -1.6), (0, -3.2)]
        line1 = [(0, 3.2), (0, 1.7), (3.95, 1.5), (3.95, 0), (3.95, -1.5), (0, -1.7), (0, -3.2)]
        mk = lambda pts: DashedVMobject(VMobject().set_points_as_corners([[x, cy + y, 0] for x, y in pts]), num_dashes=34, dashed_ratio=0.62).set_stroke(RED, 13)
        ln = mk(line0)
        isl = VGroup()
        for x in (-2.6, 1.15, 3.0):
            isl.add(VGroup(*[Ellipse(width=w, height=w * 0.6).set_fill('#F7E3A1', 1).set_stroke(INK, 4).move_to([x + dx, cy + dy, 0]) for dx, dy, w in ((0, 0, 0.62), (-0.45, 0.42, 0.36), (0.42, -0.4, 0.4))]))
        star = Star(5, outer_radius=0.28, inner_radius=0.12).set_fill(YELLOW, 1).set_stroke(INK, 3).move_to([3.0, cy, 0])
        xm = zh('聖誕島', 34, INK).move_to([3.1, cy - 0.85, 0])
        kb = pill('都是吉里巴斯的島', ORANGE, 38).move_to([0, cy - 2.6, 0])
        L, R = pill('星期六', PURPLE, 48).move_to([-2.4, cy + 2.55, 0]), pill('星期五', BLUE, 48).move_to([2.4, cy + 2.55, 0])
        nm = pill('換日線', RED, 40).move_to([0, cy + 3.35, 0])
        self.say('因為有一條「換日線」！\n它把吉里巴斯切成兩天', 'The Date Line split Kiribati into two days', sea, isl, star, xm, ln, L, R, nm, kb)
        self.play(L.animate.scale(1.12), run_time=0.7, rate_func=there_and_back)
        self.play(R.animate.scale(1.12), run_time=0.7, rate_func=there_and_back)
        self.until(36.3)
        self.say('1995 年起，他們乾脆\n把線往東邊推過去！', 'From 1995, they pushed the line east!')
        g = Rectangle(width=3.95, height=3.1).set_fill('#C9B8FF', 0.6).set_stroke(width=0).move_to([1.975, cy, 0])
        t = ValueTracker(0)
        self.remove(ln)
        mv = always_redraw(lambda: mk([(a[0] + (b[0] - a[0]) * t.get_value(), a[1] + (b[1] - a[1]) * t.get_value()) for a, b in zip(line0, line1)]))
        self.add(mv)
        self.bring_to_front(kb)
        self.play(t.animate.set_value(1), run_time=1.6, rate_func=rate_functions.ease_in_out_sine)
        ok = pill('全國變成同一天！', GREEN, 46).move_to([0, cy - 2.6, 0])
        self.play(FadeIn(g), FadeOut(kb), FadeIn(ok, scale=1.3), run_time=0.4)
        self.bring_to_front(isl, star, xm, ok)
        self.play(Indicate(star, color=None, scale_factor=1.5), run_time=0.8)
        self.until(41)
        self.clear_stage(sea, isl, star, xm, mv, L, R, nm, ok, g)

    # 5. 41-46.5 消失的一天
    def e_gone(self):
        cs = VGroup(day_card('12/30', '星期五', BLUE), day_card('12/31', '星期六', RED), day_card('1/1', '星期日', ORANGE)).arrange(RIGHT, buff=0.35).move_to(P(0, 0.9))
        yr = pill('聖誕島的 1994 年底', NIGHT, 46).move_to(P(0, 3.4))
        self.say('代價：1994/12/31\n在聖誕島直接消失！', 'The price: Dec 31, 1994 never happened there', yr, cs)
        self.wait(0.6)
        self.play(cs[1].animate.rotate(0.5).shift(DOWN * 3.2).set_opacity(0), run_time=0.9, rate_func=rate_functions.ease_in_sine)
        self.remove(cs[1])
        hole = DashedVMobject(RoundedRectangle(corner_radius=0.25, width=2.5, height=3.2), num_dashes=26).set_stroke(WHITE, 7).move_to(P(0, 0.9))
        q = zh('不見了', 50, WHITE).move_to(hole)
        ar = CurvedArrow(P(-2.85, -0.95), P(2.85, -0.95), angle=PI / 3.2, color=RED, stroke_width=11)
        n = pill('睡一覺，跳過一整天', RED, 50).move_to(P(0, -3.05))
        self.play(FadeIn(hole), FadeIn(q), Create(ar), run_time=0.6)
        self.play(FadeIn(n, scale=1.3), run_time=0.35)
        self.until(46.3)
        self.clear_stage(yr, cs[0], cs[2], hole, q, ar, n)

    # 6. 46.3-52.5 回到台灣倒數，接回開頭
    def f_loop(self):
        self.clock = clock_face(24 - 3 / 60)
        m = mascot(1.0).move_to(P(0, -0.65))
        disc = zh('影片為簡化說明', 40, INK).move_to(P(0, -3.45))
        self.say('你倒數的時候，他們的\n新年已經過了 6 小時！', 'When you count down, they are 6 hours ahead', self.clock, m, disc)
        for k, c in ((3, BLUE), (2, PURPLE), (1, RED)):
            d = VGroup(*sticker(Circle(0.75), c, 0.05), zh(str(k), 84, WHITE)).move_to(P(0, 1.65))
            new = clock_face(24 - k / 60)
            self.remove(self.clock); self.add(new); self.clock = new
            self.play(FadeIn(d, scale=1.5), run_time=0.25)
            self.wait(0.5)
            self.remove(d)
        self.remove(self.clock); self.clock = clock_face(24); self.add(self.clock)
        fs = VGroup(firework(P(-2.9, 0.9), 1.1), firework(P(2.9, 0.9), 1.1, (WHITE, PINK, YELLOW)), firework(P(-2.9, -1.9), 0.8, (PINK, YELLOW, WHITE)), firework(P(2.9, -1.9), 0.8))
        hny = pill('新年快樂！', RED, 64).move_to(P(0, 1.65))
        self.play(FadeIn(fs, scale=0.6), FadeIn(hny, scale=1.4), run_time=0.4)
        self.play(m.animate.shift(UP * 0.35), fs.animate.scale(1.08), run_time=0.8, rate_func=there_and_back)
        self.play(Rotate(m, 0.2, rate_func=wiggle), run_time=1.0)
        self.until(52.5)
