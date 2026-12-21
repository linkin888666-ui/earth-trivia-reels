"""地球冷知識訓練家：冬至為什麼白天最短？（約 52 秒，無配音）
渲染：cd episodes/2026-12-21-solstice
      manim -ql solstice.py Solstice   # 低畫質預覽
      manim -qh solstice.py Solstice   # 1080x1920 正式輸出
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'manim_kit'))
from trivia_style import *

TILT = 23.4 * DEGREES
SOFT = '#6E6880'


def sun(r=0.8):
    rays = VGroup(*[Line(UP * r * 1.25, UP * r * 1.6).set_stroke(ORANGE, 12).rotate(i * PI / 4, about_point=ORIGIN)
                    for i in range(8)])
    return VGroup(rays, *sticker(Circle(radius=r), YELLOW, 0.05))


def earth(r=1.0, night=None, axis=True):
    """側面看的地球，地軸往右歪 23.4 度。night: 'R'/'L' 表示哪一側是夜晚。"""
    ball = VGroup(*sticker(Circle(radius=r), BLUE, 0.05))
    land = VGroup(Ellipse(width=0.75, height=0.5).move_to([-0.35, 0.42, 0]),
                  Ellipse(width=0.5, height=0.7).move_to([0.4, 0.1, 0]),
                  Ellipse(width=0.6, height=0.4).move_to([-0.2, -0.45, 0])).set_fill(GREEN, 1).set_stroke(width=0).scale(r, about_point=ORIGIN)
    g = VGroup()
    if axis:
        ax = Line(DOWN * r * 1.45, UP * r * 1.45).set_stroke(RED, 9)
        g.add(ax)
    g.add(ball, land)
    g.rotate(-TILT, about_point=ORIGIN)
    if night:
        a = -PI / 2 if night == 'R' else PI / 2
        g.add(Sector(radius=r, start_angle=a, angle=PI).set_fill(INK, 0.55).set_stroke(width=0))
    g.add(Dot(ORIGIN, radius=0.01).set_opacity(0))
    return g


def tangyuan():
    balls = VGroup(*[VGroup(*sticker(Circle(radius=0.36), c, 0.02)).move_to([x, y, 0]) for x, y, c in
                     [(-0.85, 0.12, WHITE), (0.0, 0.28, PINK), (0.85, 0.12, WHITE), (-0.42, 0.05, PINK), (0.42, 0.05, WHITE)]])
    bowl = VGroup(*sticker(Sector(radius=1.5, start_angle=PI, angle=PI), RED, 0.05))
    return VGroup(balls, bowl)


class Solstice(TriviaScene):
    TITLE_ZH = '冬至為什麼白天最短？'
    TITLE_EN = 'Why is this the shortest day?'

    def until(self, t):
        left = t - self.renderer.time
        if left > 0.04:
            self.wait(left)

    def build(self):
        # 1. 0-5.5 日曆＋湯圓
        self.say('12/22 冬至，\n一年中白天最短的一天', 'Dec 22: the shortest day of the year')
        page = VGroup(*sticker(RoundedRectangle(corner_radius=0.3, width=3.4, height=3.7), WHITE, 0.05))
        head = RoundedRectangle(corner_radius=0.3, width=3.4, height=0.95).set_fill(RED, 1).set_stroke(INK, 5).align_to(page[1], UP)
        cal = VGroup(page, head, zh('12月', 46, WHITE).move_to(head), zh('22', 130, INK).move_to(page).shift(DOWN * 0.25),
                     zh('冬至', 44, RED).move_to(page).shift(DOWN * 1.4)).move_to(STAGE + LEFT * 2.0 + UP * 1.7)
        m = mascot(0.85).move_to(STAGE + RIGHT * 2.2 + UP * 1.6)
        bowl = tangyuan().move_to(STAGE + DOWN * 2.3)
        self.play(FadeIn(cal, shift=DOWN * 0.4), GrowFromCenter(m), run_time=0.6)
        self.play(FadeIn(bowl, shift=UP * 0.4), run_time=0.5)
        self.play(Rotate(m.electron, 2 * PI, about_point=m[1].get_center()), Wiggle(bowl), run_time=1.3)
        hrs = zh('台北白天只有約 10 個半小時', 40, PURPLE).move_to(STAGE + DOWN * 0.75)
        self.play(FadeIn(hrs, scale=1.2), run_time=0.4)
        self.until(5.5)

        # 2. 5.5-11 影子
        self.say('中午的影子，\n也是一年中最長的', 'Your noon shadow is the longest of the year')
        self.play(FadeOut(VGroup(cal, m, bowl, hrs)), run_time=0.35)
        gy = STAGE[1] - 2.6
        ground = Rectangle(width=9, height=1.6).set_fill('#BFE3A0', 1).set_stroke(width=0).move_to([0, gy - 0.8, 0])
        gl = Line([-4.5, gy, 0], [4.5, gy, 0]).set_stroke(INK, 6)
        m = mascot(0.9).move_to([0.9, gy + 1.0, 0])
        s = sun(0.65).move_to([1.1, gy + 5.9, 0])
        sh = Ellipse(width=1.0, height=0.34).set_fill(INK, 0.45).set_stroke(width=0).move_to([0.8, gy - 0.3, 0])
        lab = zh('夏至中午', 44, ORANGE).move_to([-2.4, gy + 4.9, 0])
        self.play(FadeIn(VGroup(ground, gl, sh, m, s, lab)), run_time=0.4)
        self.wait(0.8)
        lab2 = zh('冬至中午', 44, PURPLE).move_to(lab)
        # 影子長度 = 身高 / tan(41.5度)，約 1.13 倍
        sh2 = Ellipse(width=2.9, height=0.34).set_fill(INK, 0.45).set_stroke(width=0).move_to([-0.35, gy - 0.3, 0])
        self.play(s.animate.move_to([3.2, gy + 3.7, 0]), Transform(sh, sh2), FadeOut(lab), FadeIn(lab2), run_time=1.3)
        arr = DoubleArrow([-1.8, gy - 0.9, 0], [1.1, gy - 0.9, 0], buff=0, color=RED, stroke_width=9)
        self.play(GrowFromCenter(arr), run_time=0.4)
        self.until(11)

        # 3. 11-17 歪著繞太陽
        self.say('因為地球是歪著身體\n繞太陽轉的', 'Because Earth is tilted as it circles the Sun')
        self.play(FadeOut(VGroup(ground, gl, sh, m, s, lab2, arr)), run_time=0.35)
        c = STAGE + DOWN * 0.45
        orb = Ellipse(width=6.2, height=5.0).move_to(c)
        dash = DashedVMobject(orb, num_dashes=44).set_stroke(PURPLE, 6)
        s = sun(0.62).move_to(c)
        e = earth(0.68)
        tr = ValueTracker(0.5)      # 從左邊（6 月）轉到右邊（12 月）
        off = e.get_center() - e[-1].get_center()
        def place(mob):
            mob.shift(orb.point_from_proportion(tr.get_value() % 1) - mob[-1].get_center())
        place(e)
        self.play(FadeIn(dash), FadeIn(s, scale=0.6), FadeIn(e, scale=0.6), run_time=0.5)
        t = zh('歪了約 23.4 度', 44, RED).move_to(STAGE + UP * 3.7)
        self.play(FadeIn(t), run_time=0.3)
        e.add_updater(place)
        self.play(tr.animate.set_value(1.0), run_time=3.2, rate_func=smooth)
        e.clear_updaters()
        dec = zh('12 月', 40, INK).next_to(e, DOWN, buff=0.25)
        self.play(FadeIn(dec), run_time=0.3)
        self.until(17)

        # 4. 17-24 北半球偏離太陽
        self.say('12月，北半球歪向\n背對太陽的那一邊', 'In December, the north leans away from the Sun')
        R = 2.1
        ec = STAGE + RIGHT * 1.35 + UP * 0.3
        big = earth(R, 'R').shift(ec)
        self.play(FadeOut(VGroup(dash, t, dec, e)), s.animate.move_to(STAGE + LEFT * 3.3 + UP * 0.3), run_time=0.5)
        self.play(FadeIn(big, scale=0.5), run_time=0.4)
        rays = VGroup(*[Arrow([-2.05, ec[1] + y, 0], [ec[0] - np.sqrt(R * R - y * y) - 0.1, ec[1] + y, 0], buff=0, color=ORANGE,
                              stroke_width=9, max_tip_length_to_length_ratio=0.4) for y in (-1.2, 0, 1.2)])
        self.play(LaggedStart(*[GrowArrow(r) for r in rays], lag_ratio=0.15), run_time=0.6)
        # 台灣所在的北緯 25 度圈（側視投影），晨昏線在 x=0
        A = np.array([np.sin(TILT), np.cos(TILT), 0]); P = np.array([np.cos(TILT), -np.sin(TILT), 0])
        lat = 25 * DEGREES
        cen = A * np.sin(lat); h = np.cos(lat); s0 = -cen[0] / P[0]
        pt = lambda k: ec + R * (cen + P * k)
        day = Line(pt(-h), pt(s0)).set_stroke(YELLOW, 20)
        nig = Line(pt(s0), pt(h)).set_stroke(PURPLE, 20)
        self.play(Create(day), run_time=0.5); self.play(Create(nig), run_time=0.6)
        dl = VGroup(*sticker(RoundedRectangle(corner_radius=0.2, width=2.7, height=0.8), YELLOW, 0.03))
        dl.add(zh('白天：短', 40, INK).move_to(dl)); dl.move_to(STAGE + LEFT * 1.3 + UP * 3.6)
        nl = VGroup(*sticker(RoundedRectangle(corner_radius=0.2, width=2.7, height=0.8), PURPLE, 0.03))
        nl.add(zh('晚上：長', 40, WHITE).move_to(nl)); nl.move_to(STAGE + RIGHT * 2.6 + UP * 3.6)
        self.play(FadeIn(dl, scale=0.6), run_time=0.3); self.play(FadeIn(nl, scale=0.6), run_time=0.3)
        tw = zh('台灣繞一圈的路線', 34, SOFT).move_to([ec[0] + 0.95, ec[1] - R - 0.8, 0])
        self.play(FadeIn(tw), run_time=0.3)
        self.until(24)

        # 5. 24-30 直射／斜射
        self.say('陽光斜斜照過來，\n熱量就被攤開', 'Slanted sunlight spreads out, so it feels weaker')
        self.play(FadeOut(VGroup(s, big, rays, day, nig, dl, nl, tw)), run_time=0.35)
        gy = STAGE[1] - 1.9
        def panel(x0, alt, name, col):
            w = 1.1; d = np.array([-np.cos(alt), -np.sin(alt), 0]); half = w / np.sin(alt) / 2
            L = 3.6 / np.sin(alt) if alt > 1.2 else 3.5
            a, b = np.array([x0 - half, gy, 0]), np.array([x0 + half, gy, 0])
            beam = Polygon(a, b, b - d * L, a - d * L).set_fill(YELLOW, 0.75).set_stroke(width=0)
            spot = Line(a, b).set_stroke(col, 26)
            torch = VGroup(*sticker(RoundedRectangle(corner_radius=0.12, width=1.35, height=0.75), PURPLE, 0.03))
            torch.rotate(alt - PI / 2).move_to((a + b) / 2 - d * (L + 0.1))
            nm = zh(name, 40, col).move_to([x0, gy - 0.75, 0])
            return VGroup(beam, torch), spot, nm
        g = Line([-4.3, gy - 0.12, 0], [4.3, gy - 0.12, 0]).set_stroke(INK, 6)
        b1, s1, n1 = panel(-2.55, 88 * DEGREES, '直直照：集中', RED)
        b2, s2, n2 = panel(0.55, 41.5 * DEGREES, '斜斜照：攤開', BLUE)
        n2.shift(RIGHT * 1.3)
        self.play(Create(g), FadeIn(b1), run_time=0.5)
        self.play(GrowFromCenter(s1), FadeIn(n1), run_time=0.5)
        self.wait(0.5)
        self.play(FadeIn(b2), run_time=0.5)
        self.play(GrowFromCenter(s2), FadeIn(n2), run_time=0.7)
        self.play(Indicate(s2, scale_factor=1.15, color=BLUE), run_time=0.7)
        self.until(30)

        # 6. 30-36 太陽路線
        self.say('太陽在天上走的路變短，\n白天就變短了', "The Sun's path is shorter, so the day is shorter")
        self.play(FadeOut(VGroup(g, b1, s1, n1, b2, s2, n2)), run_time=0.35)
        gy = STAGE[1] - 2.4
        ground = Rectangle(width=9, height=1.6).set_fill('#BFE3A0', 1).set_stroke(width=0).move_to([0, gy - 0.8, 0])
        gl = Line([-4.5, gy, 0], [4.5, gy, 0]).set_stroke(INK, 6)
        hi = ArcBetweenPoints([3.7, gy, 0], [-3.7, gy, 0], angle=PI * 1.08)
        lo = ArcBetweenPoints([2.7, gy, 0], [-2.7, gy, 0], angle=PI * 0.78)
        hd = DashedVMobject(hi, num_dashes=40).set_stroke(ORANGE, 8)
        ld = DashedVMobject(lo, num_dashes=24).set_stroke(PURPLE, 8)
        m = mascot(0.42).move_to([0, gy + 0.46, 0])
        hl = zh('夏至', 44, ORANGE).move_to([0, hi.get_top()[1] + 0.95, 0])
        ll = zh('冬至', 44, PURPLE).move_to([0, lo.get_top()[1] + 0.95, 0])
        self.play(FadeIn(VGroup(ground, gl, m)), run_time=0.3)
        self.play(Create(hd), FadeIn(hl), Create(ld), FadeIn(ll), run_time=0.7)
        sa, sb = sun(0.42).move_to(hi.get_start()), sun(0.42).move_to(lo.get_start())
        self.add(sa, sb)
        # 台北：夏至約 13.7 小時、冬至約 10.6 小時
        self.play(MoveAlongPath(sa, hi, rate_func=linear, run_time=3.42), MoveAlongPath(sb, lo, rate_func=linear, run_time=2.65))
        self.until(36)

        # 7. 36-42.5 破解誤會
        self.say('冬天冷，不是因為離太陽遠！\n1月初反而最近', "Winter isn't about distance: we're closest in early January")
        self.play(FadeOut(VGroup(ground, gl, m, hd, ld, hl, ll, sa, sb)), run_time=0.35)
        c = STAGE + UP * 0.4
        orb = DashedVMobject(Ellipse(width=6.4, height=4.4).move_to(c), num_dashes=48).set_stroke(PURPLE, 6)
        s = sun(0.7).move_to(c + RIGHT * 0.75)
        e1, e2 = earth(0.5).shift(c + RIGHT * 3.2), earth(0.5).shift(c + LEFT * 3.2)
        self.play(FadeIn(orb), FadeIn(s), run_time=0.4)
        l1 = VGroup(zh('1月初', 40, RED), zh('1.47 億公里', 32, RED)).arrange(DOWN, buff=0.08).move_to(c + RIGHT * 2.9 + DOWN * 2.6)
        l2 = VGroup(zh('7月初', 40, BLUE), zh('1.52 億公里', 32, BLUE)).arrange(DOWN, buff=0.08).move_to(c + LEFT * 2.9 + DOWN * 2.6)
        d1 = Line(c + RIGHT * 2.1, c + RIGHT * 2.6).set_stroke(RED, 12)
        d2 = Line(c + LEFT * 0.6, c + LEFT * 2.6).set_stroke(BLUE, 12)
        self.play(FadeIn(e2, scale=0.5), FadeIn(l2), Create(d2), run_time=0.7)
        self.play(FadeIn(e1, scale=0.5), FadeIn(l1), Create(d1), run_time=0.7)
        near = zh('最近！', 54, RED).move_to(c + RIGHT * 2.6 + UP * 2.6)
        self.play(FadeIn(near, scale=1.6), run_time=0.3)
        ex = zh('示意圖，距離差有誇大', 28, SOFT).move_to(c + DOWN * 3.65)
        self.play(FadeIn(ex), run_time=0.25)
        self.until(42.5)

        # 8. 42.5-47 南半球
        self.say('同一天，\n澳洲正在過夏天！', 'On the same day, Australia is in summer!')
        self.play(FadeOut(VGroup(orb, s, e1, e2, l1, l2, d1, d2, near, ex)), run_time=0.35)
        def card(col, name, y):
            bx = VGroup(*sticker(RoundedRectangle(corner_radius=0.35, width=8.0, height=3.6), col, 0.05))
            return VGroup(bx, zh(name, 54, INK).move_to(bx).shift(LEFT * 1.9)).move_to([0, y, 0])
        ca, cb = card(ICE, '台灣：冬至', STAGE[1] + 2.2), card('#FFE08A', '澳洲：夏至', STAGE[1] - 1.85)
        ma, mb = mascot(0.8).move_to(ca).shift(RIGHT * 2.1), mascot(0.8).move_to(cb).shift(RIGHT * 2.1 + DOWN * 0.1)
        scarf = VGroup(*sticker(RoundedRectangle(corner_radius=0.15, width=1.6, height=0.36), RED, 0.02),
                       *sticker(RoundedRectangle(corner_radius=0.1, width=0.36, height=0.8), RED, 0.02).shift(RIGHT * 0.45 + DOWN * 0.4)).move_to(ma[1]).shift(DOWN * 0.9)
        bowl = tangyuan().scale(0.45).move_to(ca).shift(LEFT * 1.9 + DOWN * 1.05)
        gls = VGroup(*[RoundedRectangle(corner_radius=0.12, width=0.52, height=0.38).set_fill(INK, 1).set_stroke(width=0).move_to(mb[1].get_center() + np.array([x, 0.12, 0])) for x in (-0.31, 0.31)],
                     Line(LEFT * 0.12, RIGHT * 0.12).set_stroke(INK, 8).move_to(mb[1].get_center() + UP * 0.16))
        s = sun(0.4).move_to(cb.get_center() + LEFT * 3.1 + UP * 1.0)
        self.play(FadeIn(VGroup(ca, bowl, ma, scarf), shift=RIGHT * 0.4), run_time=0.45)
        self.play(FadeIn(VGroup(cb, s, mb, gls), shift=LEFT * 0.4), run_time=0.45)
        self.play(Wiggle(bowl), Rotate(s[0], PI / 4), Rotate(mb.electron, 2 * PI, about_point=mb[1].get_center()), run_time=1.5)
        self.until(47)

        # 9. 47-52.5 單字卡
        self.say('冬至過後，\n白天會一天天變長！', 'After the solstice, days slowly get longer')
        self.play(FadeOut(VGroup(ca, bowl, ma, scarf, cb, s, mb, gls)), run_time=0.35)
        bx = VGroup(*sticker(RoundedRectangle(corner_radius=0.4, width=7.6, height=3.6), PURPLE))
        w = VGroup(zh('今日單字', 36, WHITE), en('solstice', 92, YELLOW), zh('至日（冬至、夏至）', 48, WHITE)).arrange(DOWN, buff=0.22).move_to(bx)
        wc = VGroup(bx, w).move_to(STAGE + UP * 1.1)
        m3 = mascot(0.6).next_to(wc, DOWN, buff=0.35).shift(LEFT * 2.3)
        disc = zh('影片為簡化說明', 40, SOFT).next_to(wc, DOWN, buff=0.6).shift(RIGHT * 1.1)
        self.play(FadeIn(wc, scale=0.6), run_time=0.45)
        self.play(GrowFromCenter(m3), FadeIn(disc), run_time=0.45)
        self.play(Rotate(m3.electron, 2 * PI, about_point=m3[1].get_center()), run_time=1.0)
        self.until(52.5)
