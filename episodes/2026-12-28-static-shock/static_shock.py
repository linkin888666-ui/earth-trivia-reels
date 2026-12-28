"""地球冷知識訓練家：冬天摸門把為什麼會被電？（約 52 秒，無配音）
渲染：cd episodes/2026-12-28-static-shock
      manim -qh static_shock.py StaticShock   # 1080x1920 正式輸出
配樂：python3 ../../music.py 52.5 cold
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'manim_kit'))
from trivia_style import *

SKIN, WOOD, WOOD2, CARPET = '#FFD9BD', '#C98A4B', '#A86D35', '#E8607A'
SOFT = '#6E6880'
SY = STAGE[1]


def P(x, y):
    """圖解區座標：(0, 0) 是圖解區中心。"""
    return np.array([x, SY + y, 0.0])


def electron(p, r=0.2):
    """帶負電的電子：藍色小球加一條白色減號。"""
    return VGroup(Circle(r).set_fill(BLUE, 1).set_stroke(INK, 3), Line(LEFT * r * 0.5, RIGHT * r * 0.5).set_stroke(WHITE, 5)).move_to(p)


def bolt(a, b, seed=1, n=6, amp=0.2):
    """從 a 到 b 的鋸齒火花。"""
    rng = np.random.default_rng(seed)
    d = normalize(b - a)
    perp = np.array([-d[1], d[0], 0])
    pts = [a] + [a + (b - a) * i / n + perp * amp * (1 if i % 2 else -1) * rng.uniform(0.6, 1.3) for i in range(1, n)] + [b]
    return VGroup(*[VMobject().set_points_as_corners(pts).set_stroke(c, w) for c, w in ((INK, 24), (YELLOW, 14), (WHITE, 4))])


def burst(p, r=1.0, col=YELLOW):
    return Star(12, outer_radius=r, inner_radius=r * 0.6).set_fill(col, 1).set_stroke(INK, 5).move_to(p)


def door(x=3.0, w=3.0, h=8.0, y=0.4):
    """右邊的木門和金屬門把。"""
    d = Rectangle(width=w, height=h).set_fill(WOOD, 1).set_stroke(INK, 6).move_to(P(x, y))
    inner = VGroup(*[RoundedRectangle(corner_radius=0.15, width=w * 0.6, height=h * 0.3).set_fill(WOOD2, 0.55).set_stroke(INK, 3).move_to(P(x + 0.2, y + k)) for k in (h * 0.29, -h * 0.29)])
    return VGroup(d, inner)


def knob(p, r=0.62):
    return VGroup(Circle(r * 1.25).set_fill('#D99A2B', 1).set_stroke(INK, 5), Circle(r).set_fill(GOLD, 1).set_stroke(INK, 5),
                  Circle(r * 0.28).set_fill(WHITE, 0.8).set_stroke(width=0).shift(np.array([-0.3, 0.32, 0]) * r)).move_to(p)


def hand(tip, s=1.0, sleeve=BLUE):
    """往右指的卡通手，tip 是食指指尖。"""
    def rr(w, h, x, y, col=SKIN):
        return RoundedRectangle(corner_radius=min(w, h) * 0.48, width=w, height=h).set_fill(col, 1).set_stroke(INK, 6).move_to([x, y, 0])
    arm = Rectangle(width=2.6, height=1.35).set_fill(sleeve, 1).set_stroke(INK, 6).move_to([-4.3, -0.4, 0])
    cuff = RoundedRectangle(corner_radius=0.15, width=0.5, height=1.7).set_fill(WHITE, 1).set_stroke(INK, 6).move_to([-3.05, -0.4, 0])
    palm = RoundedRectangle(corner_radius=0.5, width=1.7, height=1.7).set_fill(SKIN, 1).set_stroke(INK, 6).move_to([-2.1, -0.4, 0])
    index = rr(2.1, 0.55, -1.05, 0.12)
    curls = VGroup(*[rr(0.95, 0.46, -1.3, y) for y in (-0.36, -0.76, -1.08)])
    thumb = rr(1.15, 0.5, -1.95, 0.42).rotate(0.35)
    hide = Rectangle(width=0.5, height=0.42).set_fill(SKIN, 1).set_stroke(width=0).move_to([-1.95, 0.1, 0])
    return VGroup(arm, palm, cuff, index, hide, curls, thumb).scale(s, about_point=ORIGIN).shift(tip)


def key(p, s=1.0):
    """往右伸的金屬鑰匙，p 是鑰匙尖。"""
    g = VGroup(Rectangle(width=1.7, height=0.26).set_fill('#C7CEDB', 1).set_stroke(INK, 5).move_to([-0.85, 0, 0]),
               *[Rectangle(width=0.2, height=0.28).set_fill('#C7CEDB', 1).set_stroke(INK, 5).move_to([x, -0.24, 0]) for x in (-0.2, -0.55)],
               Annulus(inner_radius=0.2, outer_radius=0.52).set_fill('#C7CEDB', 1).set_stroke(INK, 5).move_to([-2.05, 0, 0]))
    return g.scale(s, about_point=ORIGIN).shift(p)


def drop(p, r=0.24):
    c = np.array([0, 0, 0])
    pts = [c + UP * r * 1.7] + [c + r * np.array([np.cos(a), np.sin(a), 0]) for a in np.linspace(0.5, -PI - 0.5, 16)]
    return Polygon(*pts).set_fill('#6FC3FF', 1).set_stroke(INK, 4).move_to(p)


def shoe(p, col=GREEN):
    return VGroup(RoundedRectangle(corner_radius=0.2, width=1.15, height=0.5).set_fill(col, 1).set_stroke(INK, 5),
                  RoundedRectangle(corner_radius=0.08, width=1.2, height=0.17).set_fill(WHITE, 1).set_stroke(INK, 4).shift(DOWN * 0.24)).move_to(p)


def walker_mascot(scale=1.0, mood='happy'):
    """拿掉吉祥物自帶的藍色小電子，避免和畫面上的電子搞混。"""
    m = mascot(scale, mood)
    m.remove(m.electron)
    return m


def carpet(y=-2.9, h=0.9):
    fl = Rectangle(width=9.2, height=h).set_fill(CARPET, 1).set_stroke(INK, 5).move_to(P(0, y))
    tuft = VGroup(*[Line(P(x, y + h / 2), P(x + 0.08, y + h / 2 + 0.24)).set_stroke('#B83E5A', 7) for x in np.arange(-4.4, 4.5, 0.22)])
    return VGroup(tuft, fl)


class StaticShock(EpisodeScene):
    TITLE_ZH = '摸門把為什麼會被電？'
    TITLE_EN = 'Why do doorknobs zap you?'
    SKY = ('#CFE3FF', '#FFF3DC')
    SPECKLE = 28

    def build(self):
        self.s1_hook()
        self.s2_rub()
        self.s3_jump()
        self.s4_dry()
        self.s5_bars()
        self.s6_safe()
        self.s7_key()
        self.s8_word()

    # 1. 0-5.5 鉤子
    def s1_hook(self):
        dr, kb = door(), knob(P(2.3, 0))
        hd = hand(P(-0.1, 0))
        z0 = bolt(P(0.05, 0.1), P(1.45, 0), 3)
        self.say('啪！被門把電到那一下，\n電壓可能超過一萬伏特！', 'That tiny zap can top 10,000 volts!', dr, kb, hd, z0)
        tag = pill('可能破 10,000 伏特！', RED, 52).move_to(P(-0.4, 3.3))
        for i in range(4):
            z = bolt(P(0.05, 0.1), P(1.45, 0), 10 + i, amp=0.28)
            self.remove(z0); self.add(z); z0 = z
            self.wait(0.12)
        st = burst(P(0.75, 0.05), 0.95)
        self.play(FadeIn(st, scale=0.3), hd.animate.shift(LEFT * 0.9), FadeOut(z0), FadeIn(tag, scale=1.5), run_time=0.3)
        ow = zh('好痛！', 60, PURPLE).move_to(P(-2.4, 1.8))
        self.play(FadeIn(ow, scale=1.4), st.animate.scale(0.8), run_time=0.3)
        self.play(self.shiver(hd, 1.0, 0.03), run_time=1.0)
        self.play(FadeOut(st), run_time=0.2)
        self.play(Indicate(tag, color=None, scale_factor=1.1), run_time=0.9)
        self.until(5.5)
        self.clear_stage(dr, kb, hd, tag, ow)

    # 2. 5.5-13 鞋子摩擦地毯
    def s2_rub(self):
        cp = carpet()
        m = walker_mascot(1.15).move_to(P(-1.9, 0.0))
        sh = VGroup(shoe(P(-2.5, -1.95)), shoe(P(-1.25, -1.95)))
        legs = VGroup(*[Line(P(x, -1.05), P(x, -1.75)).set_stroke(INK, 14) for x in (-2.45, -1.3)])
        es = VGroup(*[electron(P(x, -2.95)) for x in (-3.2, -2.3, -1.4, -0.5, 0.4, 1.3, 2.2, 3.1)])
        walker = VGroup(legs, m, sh)
        self.say('走在地毯上，\n鞋子一直摩擦地毯…', 'Your shoes rub against the carpet...', cp, es, walker)
        for k in (1, -1, 1):
            self.play(sh[0].animate.shift(RIGHT * 0.45 * k), sh[1].animate.shift(LEFT * 0.45 * k), run_time=0.35)
        self.play(sh[0].animate.shift(LEFT * 0.45), sh[1].animate.shift(RIGHT * 0.45), run_time=0.35)
        lb = pill('藍色小球＝電子', BLUE, 44).move_to(P(0, 3.75))
        self.play(FadeIn(lb, scale=1.3), run_time=0.35)
        self.until(8.7)
        self.say('地毯上的電子，\n就偷偷搬到你身上！', 'Electrons sneak from carpet to you!')
        # 吉祥物邊走，電子邊跳上來
        c = P(1.0, 0.0)
        spots = [c + 1.55 * np.array([np.cos(a), np.sin(a), 0]) for a in np.linspace(PI * 0.98, PI * 0.02, 8)]
        self.play(walker.animate.shift(RIGHT * 2.9), LaggedStart(*[e.animate(path_arc=-0.8).move_to(s) for e, s in zip(es, spots)], lag_ratio=0.15), run_time=2.4)
        t = pill('電子越積越多！', RED, 52).move_to(P(0, 2.45))
        self.play(FadeIn(t, scale=1.3), run_time=0.3)
        self.play(es.animate.scale(1.08), run_time=0.5, rate_func=there_and_back)
        self.until(13)
        self.clear_stage(cp, es, walker, lb, t)

    # 3. 13-19.5 跳過去
    def s3_jump(self):
        dr = door(3.3, 2.6, 7.4, 0.3)
        kb = knob(P(2.6, 0), 0.95)
        hd = hand(P(-1.2, 0), 1.15)
        slots = [(-1.5, 0.14), (-1.95, 0.14), (-2.4, 0.14), (-2.85, 0.1), (-3.0, -0.35), (-3.45, 0.0), (-3.5, -0.75), (-3.0, -0.85)]
        es = VGroup(*[electron(P(x, y), 0.17) for x, y in slots])
        self.say('手一靠近金屬門把，\n電子就一口氣跳過去！', 'Near metal, they all leap at once!', dr, kb, hd, es)
        self.play(VGroup(hd, es).animate.shift(RIGHT * 1.0), run_time=1.0)
        self.wait(0.3)
        a, b = P(-0.15, 0.1), P(1.4, 0)
        z = bolt(a, b, 5)
        self.add(z)
        targets = [P(2.6, 0) + 0.62 * np.array([np.cos(t), np.sin(t), 0]) for t in np.linspace(0, TAU, 9)[:-1]]
        self.play(LaggedStart(*[Succession(e.animate(run_time=0.3).move_to(a), e.animate(run_time=0.35).move_to(q)) for e, q in zip(es, targets)], lag_ratio=0.12),
                  z.animate(rate_func=wiggle).shift(UP * 0.08), run_time=1.6)
        self.play(FadeOut(z), run_time=0.15)
        t = pill('就是「靜電」在搞鬼！', PURPLE, 48).move_to(P(-0.2, 3.2))
        self.play(FadeIn(t, scale=1.3), run_time=0.35)
        cb = card(7.8, 0.95, WHITE, 0.25).move_to(P(0, -3.2))
        c = fit(zh('火花跳 1 公分，大約要 3 萬伏特', 40, INK), 7.2).move_to(cb)
        self.play(FadeIn(cb), FadeIn(c), run_time=0.3)
        self.until(19.5)
        self.clear_stage(dr, kb, hd, es, t, cb, c)

    # 4. 19.5-27 乾燥 vs 潮濕
    def s4_dry(self):
        L = card(4.0, 6.2, '#D8F0FF').move_to(P(-2.15, 0.3))
        R = card(4.0, 6.2, '#FFE3B8').move_to(P(2.15, 0.3))
        nl, nr = pill('潮濕的日子', BLUE, 40).move_to(P(-2.15, 2.8)), pill('乾冷的日子', ORANGE, 40).move_to(P(2.15, 2.8))
        ml, mr = walker_mascot(0.72).move_to(P(-2.15, -0.6)), walker_mascot(0.72, 'wow').move_to(P(2.15, -0.6))
        ring = lambda cx: VGroup(*[electron(P(cx, -0.6) + 1.12 * np.array([np.cos(a), np.sin(a), 0]), 0.16) for a in np.linspace(0, TAU, 9)[:-1]])
        el, er = ring(-2.15), ring(2.15)
        rng = np.random.default_rng(4)
        dp = VGroup(*[drop(P(-2.15 + x, y), 0.19) for x, y in [(-1.5, 1.8), (-0.6, 1.5), (0.5, 1.8), (1.45, 1.4), (-1.55, 0.4), (1.55, 0.2), (-1.5, -1.9), (1.5, -1.8)]])
        self.say('為什麼冬天特別容易？\n因為空氣很乾！', 'Why winter? The air is dry!', L, R, nl, nr, ml, mr, el, er, dp)
        self.play(dp.animate.shift(DOWN * 0.2), run_time=1.0, rate_func=there_and_back)
        self.play(self.shiver(mr, 1.0, 0.04), run_time=1.0)
        self.until(22.9)
        self.say('空氣潮濕，電子會慢慢溜走；\n乾燥時就全卡在身上。', 'Damp air drains them. Dry air traps them.')
        self.play(LaggedStart(*[e.animate.shift(1.0 * normalize(e.get_center() - P(-2.15, -0.6)) * 0.7).set_opacity(0) for e in el], lag_ratio=0.15), run_time=1.8)
        a, b = zh('溜走了～', 44, '#1E6FB8').move_to(P(-2.15, -2.35)), zh('卡住了！', 44, RED).move_to(P(2.15, -2.35))
        self.play(FadeIn(a), FadeIn(b, scale=1.4), run_time=0.35)
        self.play(er.animate.scale(1.06), run_time=0.6, rate_func=there_and_back)
        self.until(27)
        self.clear_stage(L, R, nl, nr, ml, mr, er, dp, a, b)

    # 5. 27-33.5 數字比較
    def s5_bars(self):
        base = P(0, -2.6)[1]
        gr = Line([-4.2, base, 0], [4.2, base, 0]).set_stroke(INK, 7)
        H, v = 5.0, ValueTracker(0.0)
        bar = lambda x, full, col: always_redraw(lambda: Rectangle(width=1.9, height=max(0.02, full * v.get_value())).set_fill(col, 1).set_stroke(INK, 5).move_to([x, base + full * v.get_value() / 2, 0]))
        b1, b2 = bar(-2.1, H * 1500 / 35000, BLUE), bar(2.1, H, RED)
        n1, n2 = zh('潮濕', 48, INK).move_to([-2.1, base - 0.5, 0]), zh('乾燥', 48, INK).move_to([2.1, base - 0.5, 0])
        self.say('一樣走過地毯，乾燥時\n電壓可以高 20 倍以上！', 'Same walk, over 20x the voltage when dry', gr, b1, b2, n1, n2)
        self.play(v.animate.set_value(1), run_time=1.4, rate_func=rate_functions.ease_out_cubic)
        k1 = zh('1,500 伏特', 46, '#1E6FB8').move_to([-2.1, base + 0.75, 0])
        k2 = zh('35,000 伏特', 46, RED).move_to([2.1, base + H + 0.45, 0])
        self.play(FadeIn(k1), FadeIn(k2, scale=1.4), run_time=0.35)
        t = pill('差 20 多倍！', PURPLE, 54).move_to(P(-2.0, 1.2))
        self.play(FadeIn(t, scale=1.4), run_time=0.35)
        self.play(Rotate(t, 0.08, rate_func=wiggle), run_time=1.0)
        s = zh('靜電協會 ESDA 列出的典型例子', 32, SOFT).move_to([0, base - 1.2, 0])
        self.play(FadeIn(s), run_time=0.3)
        self.until(33.5)
        self.clear_stage(gr, b1, b2, n1, n2, k1, k2, t, s)

    # 6. 33.5-40 為什麼沒事
    def s6_safe(self):
        L = card(4.0, 5.6, '#E2F8EA').move_to(P(-2.15, 0.6))
        nl = pill('靜電', GREEN, 46).move_to(P(-2.15, 2.8))
        z = bolt(P(-2.8, 1.7), P(-1.6, 0.2), 8, 5, 0.18)
        es = VGroup(*[electron(P(-2.15 + x, -0.35), 0.17) for x in (-0.5, 0, 0.5)])
        tl = VGroup(zh('電量很少', 42, INK), zh('一瞬間就沒了', 38, INK)).arrange(DOWN, buff=0.18).move_to(P(-2.15, -1.35))
        VGroup(L, nl, z, es, tl).shift(RIGHT * 2.15)
        self.say('電壓那麼高，為什麼沒事？\n因為電量超級少！', 'High voltage, but very little charge', L, nl, z, es, tl)
        self.play(z.animate.scale(1.15), run_time=0.8, rate_func=wiggle)
        self.play(FadeOut(z), FadeOut(es), run_time=0.4)
        g = zh('沒了！', 60, GREEN).move_to(P(0, 0.7))
        self.play(FadeIn(g, scale=1.4), run_time=0.3)
        self.until(36.3)
        self.play(VGroup(L, nl, tl, g).animate.shift(LEFT * 2.15), run_time=0.3)
        R = card(4.0, 5.6, '#FFDDE0').move_to(P(2.15, 0.6))
        nr = pill('插座', RED, 46).move_to(P(2.15, 2.8))
        pl = card(1.9, 1.9, WHITE, 0.25).move_to(P(2.15, 0.9))
        ho = VGroup(*[Rectangle(width=0.16, height=0.65).set_fill(INK, 1).set_stroke(width=0).move_to(P(2.15 + x, 0.9)) for x in (-0.55, 0.55)])
        tr = VGroup(zh('電會一直來', 42, INK), zh('非常危險', 42, RED)).arrange(DOWN, buff=0.18).move_to(P(2.15, -1.35))
        self.say('但插座的電會一直來，\n千萬不可以碰！', 'Never touch a wall socket!', R, nr, pl, ho, tr)
        x = VGroup(Line(P(1.0, 2.05), P(3.3, -0.25)), Line(P(3.3, 2.05), P(1.0, -0.25))).set_stroke(RED, 16)
        self.play(Create(x), run_time=0.45)
        w = pill('絕對不能碰！', RED, 54).move_to(P(0, -3.1))
        self.play(FadeIn(w, scale=1.4), run_time=0.3)
        self.until(40)
        self.clear_stage(L, nl, tl, g, R, nr, pl, ho, tr, x, w)

    # 7. 40-46.5 鑰匙
    def s7_key(self):
        dr, kb = door(3.2, 2.8, 7.4, 0.3), knob(P(2.7, 0), 0.8)
        ky = key(P(-0.7, 0), 1.15)
        hd = hand(P(-2.35, -0.05), 0.95)
        grp = VGroup(ky, hd)
        self.say('小妙招：握緊鑰匙，\n先用它碰一下門把！', 'Trick: touch the knob with a key first', dr, kb, grp)
        self.play(grp.animate.shift(RIGHT * 1.3), run_time=0.9)
        z = bolt(P(0.65, 0), P(1.7, 0), 9, 5, 0.16)
        self.add(z); self.wait(0.15)
        st = burst(P(1.15, 0), 0.65)
        self.play(FadeIn(st, scale=0.3), FadeOut(z), run_time=0.25)
        t = pill('火花跳在鑰匙上', ORANGE, 52).move_to(P(-0.6, 3.2))
        self.play(FadeIn(t, scale=1.3), run_time=0.3)
        self.play(FadeOut(st), grp.animate.shift(RIGHT * 0.95), run_time=0.4)
        ok = pill('手指比較不會痛！', GREEN, 50).move_to(P(-0.4, -2.3))
        self.play(FadeIn(ok, scale=1.3), run_time=0.3)
        w = fit(zh('只碰門把，鑰匙絕對不能靠近插座', 38, RED), 7.2)
        wb = card(7.8, 0.85, WHITE, 0.25).move_to(P(0, -3.4))
        self.play(FadeIn(VGroup(wb, w.move_to(wb))), run_time=0.3)
        self.until(46.5)
        self.clear_stage(dr, kb, grp, t, ok, wb, w)

    # 8. 46.5-52.5 單字卡
    def s8_word(self):
        bx = card(7.8, 3.6, PURPLE, 0.4)
        w = VGroup(zh('今日單字', 36, WHITE), fit(en('static electricity', 74, YELLOW), 7.0), zh('靜電', 52, WHITE)).arrange(DOWN, buff=0.25).move_to(bx)
        wc = VGroup(bx, w).move_to(STAGE + UP * 1.3)
        self.say('你上次被電到，\n是摸到什麼東西？', 'What zapped you last time?', wc)
        m = mascot(0.65).move_to(P(0, -1.75))
        zs = VGroup(bolt(P(-3.2, -1.2), P(-2.2, -2.3), 2, 4, 0.16), bolt(P(3.2, -1.2), P(2.2, -2.3), 6, 4, 0.16))
        disc = zh('影片為簡化說明', 40, INK).move_to(P(0, -3.35))
        self.play(GrowFromCenter(m), FadeIn(zs), FadeIn(disc), run_time=0.45)
        self.play(Rotate(m.electron, TAU, about_point=m[1].get_center()), zs.animate.scale(1.12), run_time=1.6, rate_func=there_and_back_with_pause)
        self.play(Rotate(m, 0.2, rate_func=wiggle), run_time=1.4)
        self.until(52.5)
