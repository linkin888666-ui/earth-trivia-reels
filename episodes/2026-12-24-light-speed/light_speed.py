"""地球冷知識訓練家：為什麼不能比光快？（光速極限，約 52 秒，無配音）
渲染：cd episodes/2026-12-24-light-speed
      manim -ql light_speed.py LightSpeed   # 低畫質預覽
      manim -qh light_speed.py LightSpeed   # 1080x1920 正式輸出
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'manim_kit'))
from trivia_style import *

SOFT = '#6E6880'
NIGHT = '#241B4B'
YC = STAGE[1]


def card(w, h, col, r=0.35):
    return VGroup(*sticker(RoundedRectangle(corner_radius=r, width=w, height=h), col, 0.05))


def pill(text, col, size=42, tcol=WHITE):
    t = zh(text, size, tcol)
    bg = card(t.width + 0.6, t.height + 0.42, col, 0.22)
    return VGroup(bg, t.move_to(bg))


def light(r=0.36, tail=True):
    """小光點：黃色圓球＋朝左的光尾巴。[-1] 是球。"""
    g = VGroup()
    if tail:
        for y, l, o in ((0.5, 1.7, 0.5), (0, 2.8, 0.9), (-0.5, 1.7, 0.5)):
            g.add(Line([-r * 0.8, y * r, 0], [-r * 0.8 - l * r, y * r, 0]).set_stroke('#FFB800', 26 * r, opacity=o))
    b = VGroup(*sticker(Circle(radius=r), YELLOW, 0.04))
    for x in (-0.32, 0.32):
        b.add(Dot([x * r, 0.12 * r, 0], radius=0.13 * r, color=INK))
    b.add(Arc(radius=0.3 * r, start_angle=PI + 0.3, angle=PI - 0.6).set_stroke(INK, 4).move_to([0, -0.32 * r, 0]))
    g.add(b)
    return g


def earth(r=1.0):
    sea = VGroup(*sticker(Circle(radius=1), BLUE, 0.04))
    land = VGroup(
        Ellipse(width=0.8, height=0.55).rotate(0.5).move_to([-0.35, 0.4, 0]),
        Ellipse(width=0.42, height=0.75).rotate(-0.25).move_to([-0.1, -0.35, 0]),
        Ellipse(width=0.5, height=0.7).rotate(0.3).move_to([0.55, 0.05, 0]),
    ).set_fill(GREEN, 1).set_stroke(width=0)
    return VGroup(sea, land).scale(r)


def moon(r=0.6):
    g = VGroup(*sticker(Circle(radius=1), '#E9E6F2', 0.03))
    for x, y, s in ((-0.35, 0.3, 0.22), (0.35, 0.05, 0.16), (-0.1, -0.45, 0.18)):
        g.add(Circle(radius=s).set_fill(GREY, 1).set_stroke(width=0).move_to([x, y, 0]))
    return g.scale(r)


def sun(r=0.8):
    rays = VGroup(*[Line([1.2 * np.cos(a), 1.2 * np.sin(a), 0], [1.5 * np.cos(a), 1.5 * np.sin(a), 0]).set_stroke(ORANGE, 10)
                    for a in np.arange(0, TAU, TAU / 12)])
    return VGroup(rays, *sticker(Circle(radius=1), '#FFB800', 0.03)).scale(r)


class LightSpeed(TriviaScene):
    TITLE_ZH = '為什麼不能比光快？'
    TITLE_EN = "Why can't anything beat light?"
    leaving = None

    def until(self, t):
        left = t - self.renderer.time
        if left > 0.04:
            self.wait(left)

    def clear_stage(self, *mobs):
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
        self.s1_race()
        self.s2_laps()
        self.s3_travel()
        self.s4_energy()
        self.s5_lhc()
        self.s6_massless()
        self.s7_word()

    # 1. 0-5.5 賽跑
    def s1_race(self):
        lanes = VGroup(*[card(8.3, 2.5, c, 0.2).move_to([0, y, 0]) for c, y in ((NIGHT, YC + 2.0), ('#CFC6F5', YC - 1.0))])
        flag = VGroup(*[Square(0.42).set_fill(INK if (i + j) % 2 else WHITE, 1).set_stroke(width=0).move_to([3.3 + 0.42 * i, YC - 2.2 + 0.42 * j + 0.15, 0])
                        for i in range(2) for j in range(13)])
        lt = light(0.55).move_to([-2.7, YC + 2.0, 0])
        m = mascot(0.62).move_to([-2.9, YC - 1.0, 0])
        self.play(FadeIn(lanes), FadeIn(flag), FadeIn(lt), FadeIn(m), run_time=0.4)
        self.say('跟光賽跑，\n你永遠贏不了！', 'You can never win a race against light!')
        self.wait(0.3)
        self.play(lt.animate(rate_func=linear).shift(RIGHT * 5.1), m.animate(rate_func=linear).shift(RIGHT * 0.5), run_time=0.45)
        win = pill('光 贏了！', RED, 54).move_to([-1.1, YC + 2.0, 0])
        self.play(FadeIn(win, scale=1.5), run_time=0.3)
        self.play(m.animate.shift(RIGHT * 1.9), run_time=1.3)
        q = zh('為什麼？', 90, PURPLE).move_to([0, YC - 3.2, 0])
        self.play(FadeIn(q, scale=1.5), run_time=0.35)
        self.until(5.4)
        self.clear_stage(lanes, flag, lt, m, win, q)

    # 2. 5.5-12 一秒七圈半
    def s2_laps(self):
        self.say('一秒鐘，光可以\n跑地球七圈半！', 'Light could circle Earth 7.5 times a second!')
        c = np.array([0, YC + 1.1, 0])
        e = earth(1.75).move_to(c)
        ring = Circle(radius=2.55).set_stroke('#FFB800', 6, opacity=0.45).move_to(c)
        lap = ValueTracker(0)
        b = light(0.34, tail=False)
        tail = VGroup(*[Arc(radius=2.55, angle=0.1).set_stroke('#FFB800', 20) for _ in range(9)])

        def place(_):
            a = PI / 2 - lap.get_value() * TAU
            b.move_to(c + 2.55 * np.array([np.cos(a), np.sin(a), 0]))
            for k, s in enumerate(tail):
                s.become(Arc(radius=2.55, start_angle=a + 0.11 * k, angle=0.12, arc_center=c).set_stroke('#FFB800', 20, opacity=0.9 * (1 - k / 9)))
        runner = VGroup(tail, b)
        runner.add_updater(place)
        place(0)
        num = always_redraw(lambda: VGroup(zh(f'{lap.get_value():.1f}', 96, RED), zh('圈', 56, INK)).arrange(RIGHT, buff=0.2, aligned_edge=DOWN).move_to([0, YC - 2.45, 0]))
        slow = zh('（慢動作）', 32, SOFT).move_to([3.1, YC + 3.9, 0])
        self.play(FadeIn(e), FadeIn(ring), FadeIn(runner), FadeIn(num), FadeIn(slow), run_time=0.4)
        self.play(lap.animate(rate_func=rate_functions.ease_in_out_sine).set_value(7.5), run_time=3.6)
        sp = pill('每秒約 30 萬公里', PURPLE, 50).move_to([0, YC - 3.75, 0])
        self.play(FadeIn(sp, scale=1.3), run_time=0.35)
        self.until(11.9)
        self.clear_stage(e, ring, runner, num, slow, sp)

    # 3. 12-18.5 月亮 1.3 秒、太陽 8 分多
    def s3_travel(self):
        self.say('從月亮到地球 1.3 秒，\n從太陽要 8 分多鐘', 'Moon to Earth: 1.3 s. Sun to Earth: over 8 min')
        rows = VGroup(*[card(8.3, 3.7, NIGHT, 0.3).move_to([0, y, 0]) for y in (YC + 2.3, YC - 1.75)])
        y1, y2 = YC + 2.65, YC - 1.35
        mo, e1 = moon(0.62).move_to([-3.1, y1, 0]), earth(0.75).move_to([3.0, y1, 0])
        su, e2 = sun(0.72).move_to([-2.8, y2, 0]), earth(0.45).move_to([3.3, y2, 0])
        l1, l2 = light(0.24, False).move_to([-2.2, y1, 0]), light(0.24, False).move_to([-1.35, y2, 0])
        p1 = DashedLine([-2.2, y1, 0], [2.1, y1, 0]).set_stroke(GREY, 4)
        p2 = DashedLine([-1.35, y2, 0], [2.7, y2, 0]).set_stroke(GREY, 4)
        self.play(*[FadeIn(x) for x in (rows, mo, e1, su, e2, p1, p2, l1, l2)], run_time=0.4)
        self.play(l1.animate(rate_func=linear).move_to([2.1, y1, 0]), l2.animate(rate_func=linear).shift(RIGHT * 0.08), run_time=1.28)
        t1 = zh('1.3 秒', 62, YELLOW).move_to([0, y1 - 1.25, 0])
        self.play(FadeIn(t1, scale=1.5), l2.animate(rate_func=linear).shift(RIGHT * 0.03), run_time=0.35)
        self.play(l2.animate(rate_func=linear).shift(RIGHT * 0.1), run_time=1.1)
        t2 = zh('約 8 分 20 秒', 62, YELLOW).move_to([0.3, y2 - 1.3, 0])
        self.play(FadeIn(t2, scale=1.5), l2.animate(rate_func=linear).shift(RIGHT * 0.03), run_time=0.35)
        self.play(l2.animate(rate_func=linear).shift(RIGHT * 0.13), run_time=max(0.1, 18.4 - self.renderer.time))
        self.clear_stage(rows, mo, e1, su, e2, p1, p2, l1, l2, t1, t2)

    # 4. 18.5-31.5 能量長條（動能比例：90%＝1、99%＝4.7、99.9%＝16.5）
    def s4_energy(self):
        self.say('越接近光速，\n想再快一點就越費力', 'Near light speed, going faster costs far more')
        base = YC - 2.7
        ax = Line([-4.1, base, 0], [4.1, base, 0]).set_stroke(INK, 8)
        head = zh('需要的能量', 44, SOFT).move_to([-2.35, YC + 3.7, 0])
        self.play(FadeIn(ax), FadeIn(head), run_time=0.3)
        xs = (-3.05, -1.0, 1.05, 3.1)
        ke = lambda b: (1 - b * b) ** -0.5 - 1
        unit = 4.6 / (ke(.999) / ke(.9))
        bars = VGroup()
        for x, b, name, col in zip(xs, (.9, .99, .999), ('90%', '99%', '99.9%'), (GREEN, '#FFB800', ORANGE)):
            k = ke(b) / ke(.9)
            h = k * unit
            bar = Rectangle(width=1.35, height=h).set_fill(col, 1).set_stroke(INK, 5).move_to([x, base, 0], aligned_edge=DOWN)
            lb = VGroup(zh(name, 44, INK), zh('光速', 30, SOFT)).arrange(DOWN, buff=0.08).move_to([x, base - 0.65, 0])
            v = zh('1 倍' if b == .9 else f'約 {k:.0f} 倍', 42, INK).next_to(bar, UP, buff=0.15)
            self.play(FadeIn(lb), GrowFromEdge(bar, DOWN), run_time=0.35 + 0.06 * k)
            self.play(FadeIn(v, scale=1.3), run_time=0.25)
            self.wait(0.35)
            bars.add(VGroup(bar, lb, v))
        self.until(24.9)
        self.say('要到 100% 光速，\n需要無限多的能量！', 'Reaching 100% would take infinite energy!')
        lb = VGroup(zh('100%', 44, RED), zh('光速', 30, SOFT)).arrange(DOWN, buff=0.08).move_to([xs[3], base - 0.65, 0])
        bar = Rectangle(width=1.35, height=6.7).set_fill(RED, 1).set_stroke(INK, 5).move_to([xs[3], base, 0], aligned_edge=DOWN)
        arr = Triangle().scale(0.62).set_fill(RED, 1).set_stroke(INK, 5).move_to([xs[3], base + 6.85, 0])
        self.play(FadeIn(lb), run_time=0.2)
        self.play(GrowFromEdge(bar, DOWN), run_time=1.5, rate_func=rate_functions.ease_in_quad)
        self.play(FadeIn(arr, shift=UP * 0.3), run_time=0.2)
        inf = VGroup(zh('∞', 100, WHITE), zh('無', 54, WHITE), zh('限', 54, WHITE)).arrange(DOWN, buff=0.15).move_to([xs[3], YC + 0.6, 0])
        fit(inf, 1.15)
        self.play(FadeIn(inf, scale=1.6), run_time=0.35)
        no = pill('誰都付不起！', PURPLE, 42).move_to([-2.2, YC + 1.6, 0])
        self.play(FadeIn(no, scale=1.3), run_time=0.35)
        self.play(Indicate(inf, color=YELLOW, scale_factor=1.12), run_time=0.9)
        self.until(31.4)
        self.clear_stage(ax, head, bars, lb, bar, arr, inf, no)

    # 5. 31.5-38.5 LHC
    def s5_lhc(self):
        self.say('科學家用超大機器推質子，\n還是差一點點', 'Even giant machines fall just short')
        c = np.array([0, YC + 1.35, 0])
        ring = VGroup(Circle(radius=2.45).set_stroke(INK, 40), Circle(radius=2.45).set_stroke('#CFC6F5', 28)).move_to(c)
        for a in np.arange(0, TAU, TAU / 8):
            ring.add(RoundedRectangle(corner_radius=0.08, width=0.75, height=0.62).set_fill(BLUE, 1).set_stroke(INK, 4).rotate(a + PI / 2).move_to(c + 2.45 * np.array([np.cos(a), np.sin(a), 0])))
        mid = VGroup(zh('大型強子對撞機', 38, INK), zh('一圈 27 公里', 38, SOFT)).arrange(DOWN, buff=0.18).move_to(c)
        fit(mid, 3.9)
        p = VGroup(*sticker(Circle(radius=0.28), RED, 0.03), zh('+', 44, WHITE))
        ang = ValueTracker(0)
        p.add_updater(lambda q: q.move_to(c + 2.45 * np.array([np.cos(ang.get_value()), np.sin(ang.get_value()), 0])))
        p.update()
        self.play(FadeIn(ring), FadeIn(mid), FadeIn(p), run_time=0.4)
        self.play(ang.animate(rate_func=rate_functions.ease_in_quad).set_value(3 * TAU), run_time=2.4)
        n = zh('99.999999%', 88, RED).move_to([0, YC - 2.25, 0])
        s = zh('光速', 44, INK).next_to(n, DOWN, buff=0.12)
        self.play(FadeIn(n, scale=1.4), FadeIn(s), ang.animate(rate_func=linear).set_value(3.6 * TAU), run_time=0.45)
        t = pill('每秒還是比光少跑約 3 公尺', PURPLE, 42).move_to([0, YC - 4.05, 0])
        self.play(FadeIn(t, scale=1.2), ang.animate(rate_func=linear).set_value(4.1 * TAU), run_time=0.4)
        self.play(ang.animate(rate_func=linear).set_value(4.1 * TAU + (38.4 - self.renderer.time) * 1.25 * TAU), run_time=max(0.1, 38.4 - self.renderer.time))
        self.clear_stage(ring, mid, p, n, s, t)

    # 6. 38.5-45 光沒有質量
    def s6_massless(self):
        self.say('那光為什麼可以？\n因為光沒有質量！', 'Why can light do it? It has no mass!')
        items = []
        for x, name, val, col, bg in ((-2.12, '小質', '有質量', ORANGE, '#FFE0C2'), (2.12, '光', '質量 0', '#E0A000', '#FFF3B8')):
            bx = card(3.95, 6.3, bg).move_to([x, YC + 0.75, 0])
            plate = card(2.7, 0.26, WHITE, 0.1).move_to([x, YC - 0.45, 0])
            body = card(2.5, 1.35, PURPLE, 0.25).move_to([x, YC - 1.3, 0])
            v = zh(val, 46, WHITE).move_to(body)
            who = mascot(0.62) if x < 0 else light(0.6, False)
            who.move_to([x, YC + 1.0 + (0.0 if x < 0 else 0.35), 0])
            nm = zh(name, 48, INK).move_to([x, YC + 3.25, 0])
            items.append(VGroup(bx, plate, body, v, nm, who))
        self.play(FadeIn(items[0]), run_time=0.4)
        self.wait(0.7)
        self.play(FadeIn(items[1]), run_time=0.4)
        w = items[1][5]
        self.play(w.animate(rate_func=there_and_back).shift(UP * 0.45), run_time=0.9)
        t = pill('沒有質量，才能用最高速跑', RED, 44).move_to([0, YC - 3.5, 0])
        self.play(FadeIn(t, scale=1.2), run_time=0.35)
        self.play(w.animate(rate_func=there_and_back).shift(UP * 0.45), run_time=0.9)
        self.until(44.9)
        self.clear_stage(*items, t)

    # 7. 45-52.5 單字卡
    def s7_word(self):
        self.say('所以你看到的陽光，\n是 8 分多鐘前出發的！', 'The sunlight you see left over 8 minutes ago!')
        bx = card(7.6, 3.6, PURPLE, 0.4)
        w = VGroup(zh('今日單字', 36, WHITE), en('speed of light', 84, YELLOW), zh('光速', 52, WHITE)).arrange(DOWN, buff=0.25).move_to(bx)
        fit(w, 6.9)
        wc = VGroup(bx, w).move_to(STAGE + UP * 1.6)
        su = sun(0.62).move_to([-3.0, YC - 2.1, 0])
        m = mascot(0.6).move_to([2.9, YC - 2.1, 0])
        lt = light(0.24).move_to([-1.5, YC - 2.1, 0])
        disc = zh('影片為簡化說明', 38, SOFT).move_to([0, YC - 3.6, 0])
        self.play(FadeIn(wc, scale=0.6), run_time=0.45)
        self.play(GrowFromCenter(m), GrowFromCenter(su), FadeIn(disc), run_time=0.4)
        self.play(FadeIn(lt), run_time=0.2)
        self.play(lt.animate(rate_func=linear).move_to([1.2, YC - 2.1, 0]), run_time=2.2)
        self.play(FadeOut(lt), Rotate(m.electron, 2 * PI, about_point=m[1].get_center()), run_time=1.0)
        self.until(52.5)
