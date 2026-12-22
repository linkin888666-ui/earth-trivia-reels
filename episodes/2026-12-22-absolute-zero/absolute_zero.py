"""地球冷知識訓練家：世界上最冷可以多冷？（絕對零度，約 52 秒，無配音）
渲染：cd episodes/2026-12-22-absolute-zero
      manim -ql absolute_zero.py AbsoluteZero   # 低畫質預覽
      manim -qh absolute_zero.py AbsoluteZero   # 1080x1920 正式輸出
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'manim_kit'))
from trivia_style import *

SOFT = '#6E6880'
COLD = '#2F7FE0'
NIGHT = '#241B4B'


def card(w, h, col, r=0.35):
    return VGroup(*sticker(RoundedRectangle(corner_radius=r, width=w, height=h), col, 0.05))


def pill(text, col, size=42, tcol=WHITE):
    t = zh(text, size, tcol)
    bg = card(t.width + 0.6, t.height + 0.42, col, 0.22)
    return VGroup(bg, t.move_to(bg))


def dancer(col, r=0.3):
    """會跳舞的小粒子（有臉）。"""
    g = VGroup(Circle(radius=r).set_fill(col, 1).set_stroke(INK, 4))
    for x in (-0.35, 0.35):
        g.add(Dot([x * r, 0.12 * r, 0], radius=0.13 * r, color=INK))
    g.add(Arc(radius=0.28 * r, start_angle=PI + 0.3, angle=PI - 0.6).set_stroke(INK, 3).move_to([0, -0.35 * r, 0]))
    return g


class Crowd(VGroup):
    """一群粒子：energy（0 到 1）決定跳動的幅度和速度。"""
    def __init__(self, center, cols, rows, gap, energy, color, seed=0, r=0.3, chill=False):
        super().__init__()
        rng = np.random.default_rng(seed)
        self.energy = ValueTracker(energy)
        self.clock = 0.0
        self.home, self.par = [], []
        for i in range(cols):
            for j in range(rows):
                self.home.append(np.array(center) + [(i - (cols - 1) / 2) * gap, (j - (rows - 1) / 2) * gap, 0])
                self.par.append((rng.uniform(0.75, 1.25, 2), rng.uniform(0, TAU, 2)))
                self.add(dancer(color, r).move_to(self.home[-1]))
        self.reach = gap * 0.36
        self.chill = chill      # True：越冷顏色越藍
        self.tick(0)

    def tick(self, dt):
        e = self.energy.get_value()
        self.clock += dt * (2 + 13 * e)
        for m, h, (f, p) in zip(self.submobjects, self.home, self.par):
            w = np.sin(self.clock * f + p) * self.reach * e
            m.move_to(h + [w[0], w[1], 0])
            if self.chill:
                m[0].set_fill(interpolate_color(ManimColor('#8CCBFF'), ManimColor(ORANGE), min(1, e)))

    def start(self):
        self.add_updater(lambda m, dt: m.tick(dt))
        return self


def thermo(h=5.0, level=0.6, col=RED):
    """溫度計，level（0 到 1）是液面高度。"""
    w = 0.62
    tube = card(w + 0.24, h, WHITE, 0.4)
    bulb = VGroup(*sticker(Circle(radius=0.62), col, 0.05)).move_to(tube.get_bottom() + UP * 0.05)
    g = VGroup(tube, bulb)
    base = tube[1].get_bottom() + UP * 0.35
    liq = RoundedRectangle(corner_radius=0.05, width=w - 0.12, height=max(0.12, (h - 0.75) * level)).set_fill(col, 1).set_stroke(width=0)
    liq.move_to(base, aligned_edge=DOWN)
    g.liq, g.bulb = liq, bulb
    g.add(liq)
    return g


def low_level(th):
    """溫度計降到底時的液柱（藍色）。"""
    liq = RoundedRectangle(corner_radius=0.05, width=0.5, height=0.12).set_fill(COLD, 1).set_stroke(width=0)
    return liq.move_to(th[0][1].get_bottom() + UP * 0.6, aligned_edge=DOWN)


def fridge():
    b = card(1.15, 1.7, ICE, 0.15)
    return VGroup(b, Line([-0.55, 0.25, 0], [0.55, 0.25, 0]).set_stroke(INK, 5),
                  Line([-0.33, 0.45, 0], [-0.33, 0.68, 0]).set_stroke(INK, 8),
                  Line([-0.33, 0.02, 0], [-0.33, -0.4, 0]).set_stroke(INK, 8))


def station():
    hill = VGroup(*sticker(Sector(radius=1.15, start_angle=0, angle=PI).stretch(0.6, 1), WHITE, 0.02))
    hut = card(1.0, 0.5, RED, 0.08).move_to(hill.get_top() + UP * 0.18)
    win = VGroup(*[Square(0.17).set_fill(YELLOW, 1).set_stroke(INK, 3).move_to(hut).shift(RIGHT * x) for x in (-0.25, 0, 0.25)])
    pole = Line(hut.get_top() + RIGHT * 0.32, hut.get_top() + RIGHT * 0.32 + UP * 0.5).set_stroke(INK, 5)
    flag = Polygon(ORIGIN, DOWN * 0.26, LEFT * 0.42 + DOWN * 0.13).set_fill(BLUE, 1).set_stroke(INK, 3).move_to(pole.get_end(), aligned_edge=UR)
    return VGroup(hill, pole, flag, hut, win)


def nebula():
    bg = VGroup(*sticker(Circle(radius=1.05), NIGHT, 0.03))
    lobes = VGroup()
    for s, op in ((1.0, 0.35), (0.75, 0.55), (0.48, 0.9)):
        for a in (0, PI):
            lobes.add(Sector(radius=0.92 * s, start_angle=a - 0.5, angle=1.0).set_fill('#7FD6FF', op).set_stroke(width=0))
    lobes.rotate(0.5, about_point=ORIGIN)
    stars = VGroup(*[Dot([x, y, 0], radius=0.03, color=WHITE) for x, y in [(-0.5, 0.65), (0.1, 0.8), (0.6, -0.6), (-0.1, -0.75), (-0.75, 0.25)]])
    return VGroup(bg, stars, lobes, Dot(ORIGIN, radius=0.12, color=YELLOW))


class AbsoluteZero(TriviaScene):
    TITLE_ZH = '世界上最冷可以多冷？'
    TITLE_EN = 'How cold can it get?'
    leaving = None

    def until(self, t):
        left = t - self.renderer.time
        if left > 0.04:
            self.wait(left)

    def clear_stage(self, *mobs):
        """記下要收掉的圖，下一次 say() 時和舊字幕一起淡出，避免空白畫面。"""
        for m in mobs:
            m.clear_updaters()
        self.leaving = VGroup(*mobs)

    def say(self, zh_s, en_s):
        if self.leaving is None:
            return super().say(zh_s, en_s)
        new = subtitle_card(zh_s, en_s)
        self.play(FadeOut(self.leaving, run_time=0.25), FadeOut(self.sub, run_time=0.2), FadeIn(new, scale=0.9), run_time=0.35)
        self.sub, self.leaving = new, None

    def build(self):
        self.s1_hook()
        self.s2_dance()
        self.s3_slow()
        self.s4_ladder()
        self.s5_lab()
        self.s6_never()
        self.s7_jitter()
        self.s8_word()

    # 1. 0-5.5 鉤子：溫度有底線
    def s1_hook(self):
        th = thermo(6.4, 0.85).move_to(STAGE + LEFT * 2.6)
        m = mascot(0.95, 'wow').move_to(STAGE + RIGHT * 1.6 + UP * 1.9)
        self.play(FadeIn(th, shift=UP * 0.3), GrowFromCenter(m), run_time=0.4)
        self.say('溫度可以一直變冷嗎？\n不行，有一條底線！', "Can it get colder forever? No!")
        self.play(Transform(th.liq, low_level(th)), th.bulb[1].animate.set_fill(COLD), run_time=1.5, rate_func=rate_functions.ease_in_quad)
        num = zh('−273.15°C', 84, COLD).move_to(STAGE + RIGHT * 1.35 + DOWN * 1.3)
        lab = zh('最冷的底線', 46, RED).next_to(num, DOWN, buff=0.3)
        self.play(FadeIn(num, scale=1.6), run_time=0.35)
        self.play(FadeIn(lab), m.animate.shift(RIGHT * 0.06).set_rate_func(there_and_back), run_time=0.3)
        self.play(Wiggle(m, scale_value=1.03, rotation_angle=0.03 * TAU, n_wiggles=8), run_time=1.2)
        self.until(5.5)
        self.clear_stage(th, m, num, lab)

    # 2. 5.5-12 溫度＝粒子跳舞
    def s2_dance(self):
        self.say('溫度，就是小粒子\n跳舞跳得多激烈', 'Temperature is how wildly tiny particles dance')
        yc = STAGE[1]
        items = []
        for x, col, bg, name, e, seed in [(-2.12, ORANGE, '#FFE0C2', '熱：跳很快', 1.0, 1), (2.12, '#8CCBFF', '#E3F4FF', '冷：跳很慢', 0.22, 2)]:
            bx = card(3.9, 5.2, bg).move_to([x, yc + 0.5, 0])
            cr = Crowd([x, yc + 0.5, 0], 3, 4, 1.15, e, col, seed)
            lb = pill(name, RED if e == 1 else COLD, 42).move_to([x, yc - 2.9, 0])
            items += [bx, cr, lb]
        self.play(FadeIn(items[0]), FadeIn(items[1]), FadeIn(items[2]), run_time=0.4)
        items[1].start()
        self.wait(1.2)
        self.play(FadeIn(items[3]), FadeIn(items[4]), FadeIn(items[5]), run_time=0.4)
        items[4].start()
        self.until(11.5)
        self.clear_stage(*items)

    # 3. 12-18 越冷越慢 → 絕對零度
    def s3_slow(self):
        self.say('越冷跳越慢，慢到底，\n就是「絕對零度」', 'The slowest possible point is absolute zero')
        yc = STAGE[1]
        bx = card(5.3, 5.3, '#E3F4FF').move_to([1.35, yc + 0.6, 0])
        cr = Crowd([1.35, yc + 0.6, 0], 4, 4, 1.2, 1.0, ORANGE, 3, chill=True)
        th = thermo(5.3, 0.9).move_to([-3.1, yc + 0.35, 0])
        self.play(FadeIn(bx), FadeIn(cr), FadeIn(th), run_time=0.4)
        cr.start()
        self.wait(0.5)
        self.play(cr.energy.animate.set_value(0.03),
                  Transform(th.liq, low_level(th)), th.bulb[1].animate.set_fill(COLD), run_time=2.6, rate_func=smooth)
        tag = pill('絕對零度 −273.15°C', COLD, 50).move_to([0.6, yc - 3.05, 0])
        self.play(FadeIn(tag, scale=1.4), run_time=0.4)
        self.until(17.6)
        self.clear_stage(bx, cr, th, tag)

    # 4. 18-30.5 溫度階梯（0 到 −273 按比例）
    def s4_ladder(self):
        self.say('地球量過最冷的氣溫：\n南極 −89.2°C', 'Coldest air measured on Earth: Antarctica')
        top, bot = STAGE[1] + 3.6, STAGE[1] - 3.55
        Y = lambda c: top + (top - bot) * c / 273.15
        x0 = -3.3
        bar = card(0.62, top - bot + 0.5, WHITE, 0.3).move_to([x0, (top + bot) / 2, 0])
        bar[1].set_fill([COLD, ICE], 1).set_sheen_direction(UP)
        ticks = VGroup(*[Line([x0 + 0.1, Y(-c), 0], [x0 + 0.31, Y(-c), 0]).set_stroke(INK, 4) for c in range(0, 274, 50)])
        zero = zh('0°C 水結冰', 34, SOFT).move_to([x0 + 0.65, Y(0), 0], aligned_edge=LEFT)
        end = zh('−273.15°C 底線', 34, RED).move_to([x0 + 0.65, Y(-273.15) - 0.05, 0], aligned_edge=LEFT)
        self.play(FadeIn(bar), FadeIn(ticks), FadeIn(zero), FadeIn(end), run_time=0.4)

        def row(c, name, icon, col, y=None):
            y = Y(c) if y is None else y
            ln = Line([x0 + 0.31, Y(c), 0], [x0 + 1.0, y, 0]).set_stroke(col, 8)
            num = zh(f'−{abs(c):g}°C', 58, col)
            nm = zh(name, 34, INK)
            tx = VGroup(num, nm).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([x0 + 1.2, y, 0], aligned_edge=LEFT)
            icon.move_to([3.1, y, 0])
            return VGroup(ln, tx, icon)

        r1 = row(-18, '家裡的冷凍庫', fridge().scale(0.85), SOFT, Y(-44))
        r2 = row(-89.2, '沃斯托克站 1983', station().scale(0.72), PURPLE, Y(-116))
        self.play(FadeIn(r1, shift=LEFT * 0.3), run_time=0.45)
        self.wait(0.9)
        self.play(FadeIn(r2, shift=LEFT * 0.3), run_time=0.45)
        self.play(Indicate(r2[1][0], color=PURPLE, scale_factor=1.12), run_time=0.7)
        self.until(24)
        self.say('宇宙已知最冷的天然地點：\n回力棒星雲 −272°C', 'Coldest known natural place: Boomerang Nebula')
        r3 = row(-272, '約 5000 光年外', nebula(), COLD, Y(-215))
        self.play(FadeIn(r3, scale=0.7), run_time=0.5)
        self.play(Rotate(r3[2][2], 0.35, rate_func=there_and_back), Indicate(r3[1][0], color=COLD, scale_factor=1.12), run_time=1.2)
        one = pill('只比 −273.15°C 高約 1 度！', RED, 36).move_to([0.6, Y(-273.15) - 0.1, 0])
        self.play(FadeOut(end), FadeIn(one, scale=1.2), run_time=0.35)
        self.until(29.6)
        self.clear_stage(bar, ticks, zero, r1, r2, r3, one)

    # 5. 30-37 實驗室紀錄
    def s5_lab(self):
        self.say('最冷紀錄在實驗室！\n2021年由德國團隊創下', 'The record was set in a German lab in 2021')
        yc = STAGE[1]
        tower = card(1.7, 7.0, '#DAD5EA', 0.3).move_to([-2.75, yc + 0.35, 0])
        shaft = RoundedRectangle(corner_radius=0.2, width=0.95, height=6.4).set_fill(NIGHT, 1).set_stroke(INK, 4).move_to(tower)
        nm = zh('122 公尺落塔', 32, SOFT).next_to(tower, DOWN, buff=0.15)
        cap = VGroup(card(0.66, 0.95, YELLOW, 0.2), *[Dot([x, y, 0], radius=0.07, color=BLUE) for x, y in [(-0.12, 0.12), (0.12, 0.05), (0, -0.18)]])
        cap.move_to([-2.75, yc + 3.0, 0])
        self.play(FadeIn(tower), FadeIn(shaft), FadeIn(nm), FadeIn(cap), run_time=0.4)
        t1 = VGroup(zh('讓超冷的原子雲', 38, INK), zh('一邊往下掉、一邊散開', 38, INK)).arrange(DOWN, buff=0.18).move_to([1.35, yc + 3.0, 0])
        self.play(FadeIn(t1), run_time=0.3)
        cloud = VGroup(*[Dot([0.13 * np.cos(k * 2.4) * np.sqrt(k), 0.13 * np.sin(k * 2.4) * np.sqrt(k), 0], radius=0.11, color=BLUE).set_stroke(INK, 2) for k in range(24)])
        cloud.move_to([1.35, yc + 1.05, 0]).scale(0.7)
        self.play(FadeIn(cloud), run_time=0.25)
        self.play(cap.animate(rate_func=rate_functions.ease_in_quad).move_to([-2.75, yc - 2.2, 0]),
                  *[d.animate.move_to(cloud.get_center() + (d.get_center() - cloud.get_center()) * 2.3) for d in cloud], run_time=1.5)
        a = zh('只比絕對零度高', 42, INK)
        b = zh('一兆分之 38 度', 58, RED)
        g = VGroup(a, b).arrange(DOWN, buff=0.2).move_to([1.35, yc - 1.55, 0])
        self.play(FadeIn(g, scale=1.3), run_time=0.4)
        n = zh('0.000000000038 度', 36, COLD).next_to(g, DOWN, buff=0.3)
        self.play(FadeIn(n), run_time=0.3)
        self.until(36.6)
        self.clear_stage(tower, shaft, nm, cap, t1, cloud, g, n)

    # 6. 37-42.5 永遠到不了
    def s6_never(self):
        self.say('可以越來越接近，\n卻永遠到不了絕對零度', 'We can get closer, but never reach it')
        yc = STAGE[1]
        gy = yc - 1.0
        L, R = -3.5, 3.4
        road = Line([-4.5, gy, 0], [4.5, gy, 0]).set_stroke(INK, 8)
        pole = Line([R, gy, 0], [R, gy + 3.4, 0]).set_stroke(INK, 9)
        flag = card(1.5, 0.95, COLD, 0.1).move_to([R - 0.75, gy + 3.0, 0])
        ft = VGroup(zh('絕對', 28, WHITE), zh('零度', 28, WHITE)).arrange(DOWN, buff=0.03).move_to(flag)
        m = mascot(0.55)
        foot = 0.66
        m.move_to([L, gy + foot, 0])
        self.play(FadeIn(road), FadeIn(pole), FadeIn(flag), FadeIn(ft), FadeIn(m), run_time=0.4)
        x = L
        goal = R - 0.75
        hops = VGroup()
        for k in range(5):
            nx = (x + goal) / 2
            arc = ArcBetweenPoints([x, gy + 0.08, 0], [nx, gy + 0.08, 0], angle=-PI / 2).set_stroke(PINK, 9)
            rt = max(0.28, 0.6 - 0.09 * k)
            self.play(m.animate(path_arc=-PI / 2).shift(RIGHT * (nx - x)), Create(arc), run_time=rt)
            hops.add(arc)
            x = nx
        t = zh('每次只能再靠近一點點', 46, PURPLE).move_to([0, gy - 2.0, 0])
        self.play(FadeIn(t, scale=1.2), run_time=0.35)
        self.until(42.0)
        self.clear_stage(road, pole, flag, ft, m, hops, t)

    # 7. 42.5-47.5 零點運動
    def s7_jitter(self):
        self.say('而且就算冷到極限，\n粒子還是會輕輕抖動！', 'Even at the limit, particles still jiggle')
        c = STAGE + UP * 0.5
        halo = VGroup(*[Circle(radius=r).set_stroke(PURPLE, 6, opacity=o) for r, o in ((2.1, 0.7), (2.5, 0.4), (2.9, 0.2))]).move_to(c)
        m = mascot(1.25).move_to(c)
        self.play(FadeIn(halo), GrowFromCenter(m), run_time=0.4)
        clock = [0.0]

        def shake(mob, dt):
            clock[0] += dt
            t = clock[0]
            mob.move_to(c + np.array([0.07 * np.sin(31 * t), 0.06 * np.sin(37 * t + 1), 0]))
        m.add_updater(shake)
        t = pill('量子世界的小祕密', PURPLE, 44).move_to(STAGE + DOWN * 3.2)
        self.play(FadeIn(t), run_time=0.3)
        self.until(47.0)
        self.clear_stage(halo, m, t)

    # 8. 47.5-52.5 單字卡
    def s8_word(self):
        self.say('所以冬天再冷，\n離「最冷」還差得遠呢！', 'Winter is still far from the coldest!')
        bx = card(7.6, 3.6, PURPLE, 0.4)
        w = VGroup(zh('今日單字', 36, WHITE), en('absolute zero', 84, YELLOW), zh('絕對零度', 48, WHITE)).arrange(DOWN, buff=0.25).move_to(bx)
        fit(w, 6.9)
        wc = VGroup(bx, w).move_to(STAGE + UP * 1.1)
        m = mascot(0.6).next_to(wc, DOWN, buff=0.35).shift(LEFT * 2.3)
        disc = zh('影片為簡化說明', 40, SOFT).next_to(wc, DOWN, buff=0.6).shift(RIGHT * 1.1)
        self.play(FadeIn(wc, scale=0.6), run_time=0.45)
        self.play(GrowFromCenter(m), FadeIn(disc), run_time=0.45)
        self.play(Rotate(m.electron, 2 * PI, about_point=m[1].get_center()), run_time=1.0)
        self.until(52.5)
