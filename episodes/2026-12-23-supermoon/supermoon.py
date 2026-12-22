"""地球冷知識訓練家：今年最大的月亮為什麼變大？（超級月亮，約 52 秒，無配音）
渲染：cd episodes/2026-12-23-supermoon
      manim -ql supermoon.py Supermoon   # 低畫質預覽
      manim -qh supermoon.py Supermoon   # 1080x1920 正式輸出
配樂：python3 ../../music.py 52.5 moon
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'manim_kit'))
from trivia_style import *

NIGHT, DUSK = '#221A4A', '#4B3C96'
PALE = '#D9D3F2'
MOON, MOON_DIM = '#FFE9A0', '#D8C486'
FAR_KM, NEAR_KM = 40.61, 35.67          # 萬公里：5/31 與 12/24 滿月（ephem 計算）
RATIO = FAR_KM / NEAR_KM                # 看起來的大小比，約 1.14


def card(w, h, col, r=0.35):
    return VGroup(*sticker(RoundedRectangle(corner_radius=r, width=w, height=h), col, 0.05))


def pill(text, col, size=42, tcol=WHITE):
    t = zh(text, size, tcol)
    bg = card(t.width + 0.6, t.height + 0.42, col, 0.22)
    return VGroup(bg, t.move_to(bg))


def moon(r=1.0, col=MOON, face=True):
    """圓圓的滿月：坑洞＋小臉。g[0][1] 是月面本體。"""
    spots = VGroup(*[Circle(radius=s).set_fill('#C9A95A', 0.45).set_stroke(width=0).move_to([x, y, 0])
                     for x, y, s in [(-0.5, 0.52, 0.2), (0.15, 0.68, 0.12), (0.62, 0.38, 0.15), (-0.68, -0.3, 0.12),
                                     (0.5, -0.58, 0.19), (-0.2, -0.72, 0.1)]])
    g = VGroup(VGroup(*sticker(Circle(radius=1), col, 0.03)), spots)
    if face:
        f = VGroup(*[Dot([x, 0.08, 0], radius=0.1, color=INK) for x in (-0.3, 0.3)],
                   Arc(radius=0.18, start_angle=PI + 0.2, angle=PI - 0.4).set_stroke(INK, 6).move_to([0, -0.2, 0]),
                   *[Circle(0.1).set_fill(PINK, 0.55).set_stroke(width=0).move_to([x, -0.14, 0]) for x in (-0.52, 0.52)])
        g.add(f)
    return g.scale(r, about_point=ORIGIN)


def glow(r):
    return VGroup(*[Circle(radius=r * k).set_fill(MOON, o).set_stroke(width=0) for k, o in ((1.65, 0.07), (1.42, 0.10), (1.2, 0.14))])


def earth(r=0.8):
    land = VGroup(Ellipse(width=0.75, height=0.5).move_to([-0.35, 0.42, 0]),
                  Ellipse(width=0.5, height=0.7).move_to([0.4, 0.1, 0]),
                  Ellipse(width=0.6, height=0.4).move_to([-0.2, -0.45, 0])).set_fill(GREEN, 1).set_stroke(width=0)
    return VGroup(VGroup(*sticker(Circle(radius=1), BLUE, 0.03)), land).scale(r, about_point=ORIGIN)


def town(gy):
    """地平線上的小房子和樹，gy 是地面高度。"""
    g = VGroup(Rectangle(width=9, height=1.5).set_fill('#2F6B57', 1).set_stroke(width=0).move_to([0, gy - 0.75, 0]),
               Line([-4.5, gy, 0], [4.5, gy, 0]).set_stroke(INK, 6))
    for x, w, h, c in [(-3.7, 1.0, 1.1, '#7A66C9'), (-2.6, 0.9, 0.75, RED), (2.7, 0.9, 0.8, ORANGE), (3.7, 1.0, 1.3, '#7A66C9')]:
        b = Rectangle(width=w, height=h).set_fill(c, 1).set_stroke(INK, 5).move_to([x, gy + h / 2, 0])
        roof = Polygon([x - w / 2 - 0.12, gy + h, 0], [x + w / 2 + 0.12, gy + h, 0], [x, gy + h + 0.45, 0]).set_fill(INK, 1).set_stroke(INK, 5)
        win = Square(0.24).set_fill(YELLOW, 1).set_stroke(INK, 3).move_to([x, gy + h * 0.55, 0])
        g.add(b, roof, win)
    return g


def finger():
    """小指（指尖在原點上方，往下延伸）。"""
    f = VGroup(*sticker(RoundedRectangle(corner_radius=0.64, width=1.34, height=2.7), '#FFD2B0', 0.03))
    nail = RoundedRectangle(corner_radius=0.26, width=0.72, height=0.74).set_fill('#FFF0E6', 1).set_stroke(INK, 3).move_to(f.get_top() + DOWN * 0.66)
    f.add(nail, *[ArcBetweenPoints([-0.25, y, 0], [0.25, y, 0], angle=0.5).set_stroke(INK, 3) for y in (-0.25, -0.4)])
    return f


class Supermoon(TriviaScene):
    TITLE_ZH = '今年最大的月亮為什麼變大？'
    TITLE_EN = 'Why is this the biggest moon of 2026?'
    leaving = None

    def construct(self):
        """夜空版背景（其餘和 TriviaScene 相同）。"""
        self.sub = None
        self.add(Rectangle(width=9, height=16).set_fill(color=[DUSK, NIGHT], opacity=1).set_stroke(width=0).set_sheen_direction(UP))
        rng = np.random.default_rng(23)
        self.add(VGroup(*[Dot([rng.uniform(-4.4, 4.4), rng.uniform(-7.6, 7.8), 0], radius=rng.uniform(0.018, 0.05), color=WHITE)
                          .set_opacity(rng.uniform(0.3, 0.9)) for _ in range(75)]))
        self.title = title_card(self.TITLE_ZH, self.TITLE_EN)
        self.play(GrowFromCenter(self.title), run_time=0.5)
        self.add(zh('地球冷知識訓練家', 30, PALE).to_edge(DOWN, buff=0.2))
        self.build()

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
        self.s2_same()
        self.s3_orbit()
        self.s4_distance()
        self.s5_compare()
        self.s6_illusion()
        self.s7_when()
        self.s8_word()

    # 1. 0-5.5 鉤子
    def s1_hook(self):
        gy = STAGE[1] - 3.3
        tw = town(gy)
        c = STAGE + UP * 0.65
        mo = VGroup(glow(1.8), moon(1.8)).move_to(c)
        m = mascot(0.6, 'wow').move_to([0, gy + 0.72, 0])
        self.play(FadeIn(tw), FadeIn(mo, shift=UP * 0.8), GrowFromCenter(m), run_time=0.6)
        self.say('平安夜的月亮，\n是今年最大的滿月！', 'The Christmas Eve moon is the biggest of 2026!')
        tag = pill('12/24 超級月亮', RED, 50).move_to(STAGE + UP * 3.6)
        self.play(FadeIn(tag, scale=1.4), run_time=0.4)
        self.play(mo.animate.scale(1.07), run_time=1.6, rate_func=there_and_back)
        self.until(5.5)
        self.clear_stage(tw, mo, m, tag)

    # 2. 5.5-11 月亮沒有變胖
    def s2_same(self):
        self.say('月亮自己沒有變胖，\n是離我們比較近！', "The Moon didn't grow. It's just closer to us!")
        c = STAGE + UP * 0.7
        mo = moon(1.75).move_to(c)
        self.play(FadeIn(mo, scale=0.8), run_time=0.4)
        y = c[1] - 2.35
        ar = DoubleArrow([-1.75, y, 0], [1.75, y, 0], buff=0, color=WHITE, stroke_width=8, max_tip_length_to_length_ratio=0.1)
        t = zh('直徑約 3474 公里', 48, YELLOW).move_to([0, y - 0.6, 0])
        s = pill('永遠一樣大', GREEN, 48).move_to([0, y - 1.75, 0])
        self.play(GrowFromCenter(ar), FadeIn(t), run_time=0.5)
        self.play(FadeIn(s, scale=1.4), run_time=0.4)
        self.play(Rotate(mo, 0.12, rate_func=wiggle), run_time=1.2)
        self.until(11)
        self.clear_stage(mo, ar, t, s)

    # 3. 11-18 橢圓軌道
    def s3_orbit(self):
        self.say('月亮繞地球的路，\n不是正圓，有點扁扁的', "The Moon's path is a slightly squashed circle")
        a, ecc = 3.15, 0.42                      # 真實離心率約 0.055，這裡誇大
        b, c = a * np.sqrt(1 - ecc ** 2), STAGE + UP * 0.35
        orb = DashedVMobject(Ellipse(width=2 * a, height=2 * b).move_to(c), num_dashes=52).set_stroke(PALE, 6)
        ea = earth(0.62).move_to(c + LEFT * a * ecc)      # 地球在焦點，左邊是近地點
        ph = ValueTracker(0.5)                   # 0.5 圈＝最遠，整數圈＝最近

        def pos():
            M = TAU * ph.get_value()
            E = M
            for _ in range(8):
                E = M + ecc * np.sin(E)
            return c + np.array([-a * np.cos(E), b * np.sin(E), 0])
        mo = moon(0.42).move_to(pos())
        self.play(FadeIn(orb), FadeIn(ea, scale=0.6), FadeIn(mo, scale=0.6), run_time=0.5)
        far = pill('最遠', BLUE, 40).move_to(c + RIGHT * 1.75)
        near = pill('最近', RED, 40).move_to(c + LEFT * 1.6 + UP * 1.4)
        self.play(FadeIn(far, scale=1.3), run_time=0.3)
        mo.add_updater(lambda k: k.move_to(pos()))
        self.play(ph.animate.set_value(2.0), run_time=3.8, rate_func=rate_functions.ease_in_out_sine)
        mo.clear_updaters()
        self.play(FadeIn(near, scale=1.3), Indicate(mo, color=None, scale_factor=1.25), run_time=0.6)
        ex = zh('示意圖，扁的程度有誇大', 30, PALE).move_to(STAGE + DOWN * 3.6)
        self.add(ex)
        self.until(18)
        self.clear_stage(orb, ea, mo, far, near, ex)

    # 4. 18-25.5 距離（按比例）
    def s4_distance(self):
        self.say('這次靠近了約 5 萬公里，\n能繞地球一圈多！', 'About 50,000 km closer than the farthest one')
        x0, k = -3.55, 6.9 / FAR_KM
        rows = []
        for y, km, name, col, val in [(STAGE[1] + 2.35, FAR_KM, '5/31 最遠的滿月', '#7CC4FF', '40.6 萬公里'),
                                      (STAGE[1] - 0.55, NEAR_KM, '12/24 最近的滿月', '#FF9AA5', '35.7 萬公里')]:
            x1 = x0 + km * k
            ln = Line([x0 + 0.5, y, 0], [x1 - 0.43, y, 0]).set_stroke(col, 12)
            nm = zh(name, 40, WHITE).move_to([x0 + 0.65, y + 0.75, 0], aligned_edge=LEFT)
            vl = zh(val, 50, col).move_to([x0 + 0.65, y - 0.65, 0], aligned_edge=LEFT)
            rows.append((earth(0.45).move_to([x0, y, 0]), ln, moon(0.38).move_to([x1, y, 0]), nm, vl, x1, y))
        for r in rows:
            self.play(FadeIn(r[0]), FadeIn(r[3]), run_time=0.3)
            self.play(Create(r[1]), FadeIn(r[2]), run_time=0.7)
            self.play(FadeIn(r[4]), run_time=0.3)
        (xa, ya), (xb, yb) = rows[0][5:], rows[1][5:]
        gap = VGroup(DashedLine([xa, ya - 0.5, 0], [xa, yb - 0.35, 0]).set_stroke(YELLOW, 5),
                     DoubleArrow([xb + 0.42, yb, 0], [xa, yb, 0], buff=0, color=YELLOW, stroke_width=8, max_tip_length_to_length_ratio=0.35),
                     zh('近 5 萬公里', 40, YELLOW).move_to([2.75, yb - 0.75, 0]))
        self.play(FadeIn(gap), run_time=0.4)
        rec = pill('2018 年以來最近的滿月', PURPLE, 46).move_to(STAGE + DOWN * 2.45)
        self.play(FadeIn(rec, scale=1.2), run_time=0.4)
        ex = zh('距離照比例，地球和月亮放大畫', 30, PALE).move_to(STAGE + DOWN * 3.6)
        self.add(ex)
        self.until(25.5)
        self.clear_stage(*[m for r in rows for m in r[:5]], gap, rec, ex)

    # 5. 25.5-32 大 14%、亮 30%（月亮大小照比例）
    def s5_compare(self):
        self.say('和最遠的滿月比，\n看起來大14%、亮30%', 'It looks up to 14% bigger and 30% brighter')
        y, r = STAGE[1] + 1.3, 1.62
        A = moon(r, MOON_DIM).move_to([-2.2, y, 0])
        gl = glow(r * RATIO).move_to([2.2, y, 0])
        B = moon(r * RATIO, '#FFF3BF').move_to([2.2, y, 0])
        la = zh('5/31 最遠', 42, '#7CC4FF').move_to([-2.2, y - 2.5, 0])
        lb = zh('12/24 最近', 42, '#FF9AA5').move_to([2.2, y - 2.5, 0])
        self.play(FadeIn(A), FadeIn(la), run_time=0.4)
        self.wait(0.4)
        self.play(FadeIn(gl), FadeIn(B, scale=0.88), FadeIn(lb), run_time=0.7)
        ring = DashedVMobject(Circle(radius=r).move_to(A), num_dashes=36).set_stroke(RED, 8)
        self.play(Create(ring), run_time=0.4)
        self.play(ring.animate.move_to(B), run_time=0.8)
        p1 = pill('大 14%', ORANGE, 54).move_to([-1.75, STAGE[1] - 2.65, 0])
        p2 = pill('亮 30%', YELLOW, 54, INK).move_to([1.75, STAGE[1] - 2.65, 0])
        self.play(FadeIn(p1, scale=1.4), run_time=0.35)
        self.play(FadeIn(p2, scale=1.4), run_time=0.35)
        self.until(32)
        self.clear_stage(A, B, gl, la, lb, ring, p1, p2)

    # 6. 32-40.5 月亮錯覺＋小指實驗
    def s6_illusion(self):
        self.say('月亮剛升起時特別大？\n那是大腦的錯覺！', 'A huge moon near the horizon? A brain trick!')
        gy, r = STAGE[1] - 3.3, 0.55
        tw = town(gy)
        lo, hi = moon(r).move_to([-1.1, gy + 0.85, 0]), moon(r).move_to([0.9, STAGE[1] + 2.5, 0])
        t1 = zh('剛升起：覺得好大', 34, YELLOW).move_to([-2.45, gy + 2.15, 0])
        t2 = zh('升到高空：覺得變小', 40, '#7CC4FF').move_to([0.9, STAGE[1] + 3.55, 0])
        self.play(FadeIn(tw), FadeIn(lo, shift=UP * 0.4), FadeIn(t1), run_time=0.5)
        self.wait(0.6)
        path = ArcBetweenPoints(lo.get_center(), hi.get_center(), angle=0.7)
        tr = DashedVMobject(path, num_dashes=18).set_stroke(PALE, 4)
        g = lo.copy()
        self.play(Create(tr), MoveAlongPath(g, path), run_time=1.1)
        self.remove(g); self.add(hi)
        self.play(FadeIn(t2), run_time=0.3)
        self.until(36)
        self.say('手臂伸直，用小指比比看：\n兩個都蓋得住！', 'Hold out your pinky: it covers both!')
        f = finger()
        tip = lambda q: q + DOWN * 0.62
        f.move_to(tip(lo.get_center()) + DOWN * 3)
        self.play(FadeIn(f, run_time=0.2), f.animate.move_to(tip(lo.get_center())), run_time=0.7)
        ok1 = pill('蓋住了', GREEN, 38).move_to(lo.get_center() + RIGHT * 1.75)
        self.play(FadeIn(ok1, scale=1.3), run_time=0.3)
        self.wait(0.4)
        self.play(f.animate.move_to(tip(hi.get_center())), run_time=0.9)
        ok2 = pill('也蓋住了', GREEN, 38).move_to(hi.get_center() + RIGHT * 1.95 + DOWN * 0.1)
        self.play(FadeIn(ok2, scale=1.3), run_time=0.3)
        self.until(40.5)
        self.clear_stage(tw, lo, hi, t1, t2, tr, f, ok1, ok2)

    # 7. 40.5-46.5 什麼時候看
    def s7_when(self):
        self.say('12/24 傍晚5點半後，\n往東邊找月亮！', 'In Taiwan: Dec 24, after 5:30 pm, look east')
        gy = STAGE[1] - 3.3
        dusk = Rectangle(width=9, height=2.6).set_fill([ORANGE, ORANGE], [0.55, 0]).set_stroke(width=0).set_sheen_direction(UP).move_to([0, gy + 1.3, 0])
        tw = town(gy)
        mo = VGroup(glow(1.1), moon(1.1)).move_to([0.9, gy - 0.6, 0])
        m = mascot(0.55).move_to([-1.3, gy + 0.66, 0])
        self.add(dusk, mo, tw)
        self.play(FadeIn(dusk), FadeIn(mo), FadeIn(tw), FadeIn(m), run_time=0.4)
        info = card(7.4, 2.0, PURPLE).move_to(STAGE + UP * 3.0)
        tx = VGroup(zh('台北月出：下午 5:20', 50, WHITE), zh('方向：東邊偏北', 42, YELLOW)).arrange(DOWN, buff=0.22).move_to(info)
        self.play(FadeIn(info), FadeIn(tx), run_time=0.4)
        self.play(mo.animate.move_to([0.9, gy + 3.0, 0]), run_time=2.6, rate_func=rate_functions.ease_out_sine)
        self.play(Rotate(m.electron, TAU, about_point=m[1].get_center()), run_time=1.0)
        self.until(46.5)
        self.clear_stage(dusk, tw, mo, m, info, tx)

    # 8. 46.5-52.5 單字卡
    def s8_word(self):
        self.say('平安夜，\n記得帶家人一起抬頭看！', 'On Christmas Eve, look up with your family!')
        bx = card(7.6, 3.6, PURPLE, 0.4)
        w = VGroup(zh('今日單字', 36, WHITE), en('supermoon', 92, YELLOW), zh('超級月亮', 48, WHITE)).arrange(DOWN, buff=0.25).move_to(bx)
        wc = VGroup(bx, w).move_to(STAGE + UP * 1.1)
        m = mascot(0.6).next_to(wc, DOWN, buff=0.35).shift(LEFT * 2.3)
        disc = zh('影片為簡化說明', 40, PALE).next_to(wc, DOWN, buff=0.6).shift(RIGHT * 1.1)
        self.play(FadeIn(wc, scale=0.6), run_time=0.45)
        self.play(GrowFromCenter(m), FadeIn(disc), run_time=0.45)
        self.play(Rotate(m.electron, TAU, about_point=m[1].get_center()), run_time=1.2)
        self.until(52.5)
