"""地球冷知識訓練家：寒流是從哪裡來的？（約 52 秒，無配音）
渲染：cd episodes/2026-12-25-cold-surge
      manim -ql cold_surge.py ColdSurge   # 低畫質預覽
      manim -qh cold_surge.py ColdSurge   # 1080x1920 正式輸出
配樂：python3 ../../music.py 52.5 cold
地圖：asia.json 由 Natural Earth 1:50m 陸地資料（公有領域）簡化、投影而成，沒有畫國界。
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'manim_kit'))
from trivia_style import *

SKY_TOP, SKY_LOW = '#BFE3FF', '#F3FAFF'
SEA, LAND, SNOW = '#8CCBF2', '#CFE8B5', '#FFFFFF'
COLD, WARM = '#8FD8FF', '#FFD9A8'
SOFT = '#6E6880'
ASIA = json.load(open(os.path.join(HERE, 'asia.json')))
K = 8.2                                 # 地圖放大倍率


def card(w, h, col, r=0.35):
    return VGroup(*sticker(RoundedRectangle(corner_radius=r, width=w, height=h), col, 0.05))


def pill(text, col, size=42, tcol=WHITE):
    t = zh(text, size, tcol)
    bg = card(t.width + 0.6, t.height + 0.42, col, 0.22)
    return VGroup(bg, t.move_to(bg))


def geo(x, y):
    return np.array([x * K, STAGE[1] + (y - 0.05) * K, 0])


def place(name):
    return geo(*ASIA['pts'][name])


def asia_map():
    """東亞地圖：海、陸地、台灣（橘色）、外框。"""
    w, h, c = 1.04 * K, 0.94 * K, geo(0, 0.05)
    g = VGroup(Rectangle(width=w, height=h).set_fill(SEA, 1).set_stroke(width=0).move_to(c))
    tp = ASIA['pts']['taipei']
    for p in ASIA['polys']:
        xs, ys = [q[0] for q in p], [q[1] for q in p]
        tw = len(p) < 60 and min(xs) - 0.01 < tp[0] < max(xs) + 0.01 and min(ys) - 0.01 < tp[1] < max(ys) + 0.01
        g.add(Polygon(*[geo(*q) for q in p]).set_fill(ORANGE if tw else LAND, 1).set_stroke(INK, 3))
    g.add(Rectangle(width=w, height=h).set_stroke(WHITE, 16).move_to(c), Rectangle(width=w + 0.12, height=h + 0.12).set_stroke(INK, 5).move_to(c))
    return g


def cold_air(r=1.0, col=COLD):
    """冷空氣角色：圓滾滾的藍色氣團。g.body 是填色本體。"""
    puffs = [(0, 0.12, 0.85), (-0.85, -0.1, 0.6), (0.85, -0.1, 0.6), (-0.45, -0.4, 0.5), (0.45, -0.4, 0.5)]
    pts = []
    for a in np.linspace(0, TAU, 240, endpoint=False):      # 從中心往外量，取最外圈的圓
        d = np.array([np.cos(a), np.sin(a)])
        hits = []
        for x, y, s in puffs:
            b = d @ [x, y]
            q = b * b - (x * x + y * y - s * s)
            if q >= 0:
                hits.append(b + np.sqrt(q))
        pts.append([*(d * max(hits)), 0])
    st = sticker(Polygon(*pts), col, 0.03)
    face = VGroup()
    for x in (-0.32, 0.32):
        face.add(Circle(0.17).set_fill(WHITE, 1).set_stroke(width=0).move_to([x, 0.1, 0]),
                 Circle(0.095).set_fill(INK, 1).set_stroke(width=0).move_to([x + 0.03, 0.07, 0]),
                 Circle(0.15).set_fill(PINK, 0.5).set_stroke(width=0).move_to([x * 1.9, -0.2, 0]))
    face.add(Circle(0.1).set_fill(INK, 1).set_stroke(width=0).move_to([0, -0.27, 0]))
    g = VGroup(st, face)
    g.body = st[1]
    return g.scale(r, about_point=ORIGIN)


def pin(p, text, col, side=RIGHT, size=34):
    dot = Dot(p, radius=0.12, color=col).set_stroke(WHITE, 4)
    lb = pill(text, col, size).next_to(dot, side, buff=0.12)
    return VGroup(dot, lb)


def heat(p, h=0.8, col=RED):
    """往上的彎彎熱氣箭頭。"""
    ys = np.linspace(0, h, 14)
    ln = VMobject().set_points_smoothly([p + np.array([0.09 * np.sin(y / h * TAU), y, 0]) for y in ys]).set_stroke(col, 8)
    tip = Triangle().scale(0.15).set_fill(col, 1).set_stroke(width=0).move_to(p + UP * (h + 0.08))
    return VGroup(ln, tip)


class ColdSurge(TriviaScene):
    TITLE_ZH = '寒流是從哪裡來的？'
    TITLE_EN = 'Where do cold surges come from?'
    leaving = None

    def construct(self):
        """第 1 格就有背景、標題、主圖和字幕（不做進場動畫）。"""
        self.sub = None
        self.add(Rectangle(width=9, height=16).set_fill(color=[SKY_LOW, SKY_TOP], opacity=1).set_stroke(width=0).set_sheen_direction(UP))
        rng = np.random.default_rng(25)
        self.add(VGroup(*[Dot([rng.uniform(-4.4, 4.4), rng.uniform(-7.4, 7.8), 0], radius=rng.uniform(0.03, 0.09), color=WHITE)
                          for _ in range(60)]))
        self.title = title_card(self.TITLE_ZH, self.TITLE_EN)
        self.add(self.title, zh('地球冷知識訓練家', 30, SOFT).to_edge(DOWN, buff=0.2))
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

    def say(self, zh_s, en_s, *enter):
        """換字幕；enter 是要同時進場的圖。第一次直接放上去。"""
        new = subtitle_card(zh_s, en_s)
        if self.sub is None:
            self.add(*enter, new)
        else:
            out = [FadeOut(self.sub, run_time=0.2)] + ([FadeOut(self.leaving, run_time=0.25)] if self.leaving else [])
            self.play(*out, FadeIn(new, scale=0.9), *[FadeIn(m) for m in enter], run_time=0.35)
        self.sub, self.leaving = new, None

    def shiver(self, m, t):
        return Rotate(m, 0.05, rate_func=lambda a: np.sin(a * TAU * t * 4) * (1 - a * 0.3), run_time=t)

    def build(self):
        self.s1_hook()
        self.s2_home()
        self.s3_why()
        self.s4_pile()
        self.s5_trip()
        self.s6_warm()
        self.s7_level()
        self.s8_word()

    # 1. 0-5.5 鉤子
    def s1_hook(self):
        mp = asia_map()
        a, b = place('baikal'), place('taipei')
        path = ArcBetweenPoints(a, b + UP * 1.25 + LEFT * 0.75, angle=0.35)
        ca = cold_air(1.1).move_to(a)
        tw = pin(b, '台灣', RED, RIGHT)
        sib = pill('西伯利亞', PURPLE, 38).move_to(a + UP * 1.55)
        self.say('台灣的冷空氣，\n是3000多公里外來的！', 'It travels over 3,000 km to reach Taiwan!', mp, sib, tw, ca)
        trail = DashedVMobject(path, num_dashes=16).set_stroke(BLUE, 9)
        self.add(trail.set_opacity(0), ca)
        self.play(MoveAlongPath(ca, path), trail.animate.set_stroke(opacity=1), run_time=2.4, rate_func=rate_functions.ease_in_out_sine)
        d = pill('3000 多公里', BLUE, 56).move_to([-1.95, STAGE[1] - 3.0, 0])
        self.play(FadeIn(d, scale=1.4), run_time=0.35)
        self.play(self.shiver(ca, 1.2), Indicate(tw, color=None, scale_factor=1.15), run_time=1.2)
        self.until(5.5)
        self.clear_stage(mp, sib, tw, ca, trail, d)

    # 2. 5.5-12 老家：西伯利亞（溫度比較，長度照比例）
    def s2_home(self):
        top, k = STAGE[1] + 2.0, 0.105
        head = pill('0°C', INK, 40).move_to([-3.75, top, 0])
        base = Line([-3.1, top, 0], [4.0, top, 0]).set_stroke(INK, 7)
        self.say('老家在西伯利亞，\n比冷凍庫還要冷得多！', 'Its home is Siberia, colder than your freezer!', head, base)
        ca = cold_air(0.75).move_to([1.9, top + 1.35, 0])
        fr = VGroup(card(1.15, 1.7, '#EEF3F8', 0.16), Line([-0.5, 0.2, 0], [0.5, 0.2, 0]).set_stroke(INK, 5),
                    Line([-0.38, 0.35, 0], [-0.38, 0.65, 0]).set_stroke(INK, 7), Line([-0.38, 0.02, 0], [-0.38, -0.45, 0]).set_stroke(INK, 7)).move_to([-1.5, top + 1.2, 0])
        self.play(FadeIn(fr, shift=DOWN * 0.3), FadeIn(ca, shift=DOWN * 0.3), run_time=0.4)
        for x, v, c, n in [(-1.5, 18, BLUE, '冷凍庫'), (1.9, 37, PURPLE, '雅庫次克 12 月平均')]:
            bar = Rectangle(width=1.3, height=v * k).set_fill(c, 1).set_stroke(INK, 5).next_to([x, top, 0], DOWN, buff=0)
            num = zh(f'零下 {v} 度', 50, c).next_to(bar, DOWN, buff=0.18)
            nm = zh(n, 34, INK).next_to(num, DOWN, buff=0.15)
            self.play(GrowFromEdge(bar, UP), run_time=0.8 if v > 20 else 0.5)
            self.play(FadeIn(num, scale=1.3), FadeIn(nm), run_time=0.3)
            fr.add(bar, num, nm)
        note = zh('雅庫次克：西伯利亞的城市', 32, SOFT).move_to([0, STAGE[1] - 4.05, 0])
        self.play(FadeIn(note), self.shiver(ca, 1.2), run_time=1.2)
        self.until(12)
        self.clear_stage(fr, ca, head, base, note)

    # 3. 12-19.5 為什麼那麼冷
    def s3_why(self):
        def panel(x, sky, label, col):
            bg = card(4.0, 6.2, sky, 0.3).move_to([x, STAGE[1] + 0.35, 0])
            gy = STAGE[1] - 1.75
            sn = Intersection(RoundedRectangle(corner_radius=0.3, width=4.0, height=6.2).move_to(bg),
                              Rectangle(width=5, height=2).move_to([x, gy - 1, 0])).set_fill(SNOW, 1).set_stroke(INK, 5)
            return VGroup(bg, sn, pill(label, col, 38).move_to([x, STAGE[1] - 3.35, 0])), gy
        L, gy = panel(-2.15, '#A9DBFF', '雪把陽光彈走', ORANGE)
        R, _ = panel(2.15, '#2C2560', '長夜裡熱跑掉', PURPLE)
        self.say('冬天太陽少、夜很長，\n雪地又把陽光彈回去！', 'Little sun, long nights, and shiny snow', L)
        sun = VGroup(*sticker(Circle(0.5), YELLOW, 0.03)).move_to([-3.35, gy + 1.9, 0])
        self.play(FadeIn(sun, shift=RIGHT * 0.3), run_time=0.3)
        rays = VGroup()
        for i, x in enumerate((-2.55, -1.95, -1.35)):
            s, h = sun.get_center() + RIGHT * 0.5 + DOWN * 0.12 * (2 - i), np.array([x, gy, 0])
            r1 = Line(s, h).set_stroke(ORANGE, 9)
            r2 = Arrow(h, h + np.array([0.75, 1.55, 0]), buff=0, color=ORANGE, stroke_width=9, max_tip_length_to_length_ratio=0.22)
            rays.add(r1, r2)
        for i in range(0, 6, 2):
            self.play(Create(rays[i]), run_time=0.22)
            self.play(GrowArrow(rays[i + 1]), run_time=0.28)
        self.wait(0.2)
        moon = Difference(Circle(0.5), Circle(0.46).shift(RIGHT * 0.26 + UP * 0.12)).set_fill(YELLOW, 1).set_stroke(INK, 4).move_to([3.2, STAGE[1] + 2.55, 0])
        stars = VGroup(*[Dot([x, STAGE[1] + y, 0], radius=0.05, color=WHITE) for x, y in [(0.8, 2.7), (1.7, 2.2), (2.3, 2.9), (1.2, 1.6), (3.4, 1.5)]])
        hs = VGroup(*[heat(np.array([x, gy + 0.1, 0]), 1.0) for x in (1.05, 2.15, 3.25)])
        self.play(FadeIn(R), FadeIn(moon), FadeIn(stars), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(h, shift=UP * 0.3) for h in hs], lag_ratio=0.2), run_time=0.6)
        self.play(hs.animate.shift(UP * 1.1), run_time=1.6, rate_func=linear)
        self.until(19.5)
        self.clear_stage(L, R, sun, rays, moon, stars, hs)

    # 4. 19.5-26.5 越堆越高的冷高壓
    def s4_pile(self):
        gy = STAGE[1] - 2.0
        gr = VGroup(Rectangle(width=9, height=2.4).set_fill(SNOW, 1).set_stroke(width=0).move_to([0, gy - 1.2, 0]), Line([-4.5, gy, 0], [4.5, gy, 0]).set_stroke(INK, 6),
                    Line([-4.5, gy - 2.4, 0], [4.5, gy - 2.4, 0]).set_stroke(INK, 6))
        self.say('冷空氣比較重，\n會堆成「冷高壓」！', 'Cold air is heavy and piles up: high pressure', gr)
        pile = VGroup()
        spots = [(-2.5, 0), (0, 0), (2.5, 0), (-1.25, 1), (1.25, 1), (0, 2)]
        for i, (x, lv) in enumerate(spots):
            b = cold_air(0.95).move_to([x, gy + 0.72 + lv * 1.25, 0])
            pile.add(b)
            self.play(FadeIn(b, shift=DOWN * 1.2), run_time=0.3)
        p = pill('冷高壓', BLUE, 60).move_to([0, STAGE[1] + 3.55, 0])
        self.play(FadeIn(p, scale=1.4), run_time=0.35)
        self.play(pile.animate.stretch(0.93, 1, about_edge=DOWN), run_time=0.5, rate_func=there_and_back)
        v = pill('12/25 中心氣壓：1072 百帕', RED, 44).move_to([0, gy - 0.85, 0])
        n = zh('地球平均約 1013 百帕，這麼強很少見', 32, INK).move_to([0, gy - 1.85, 0])
        self.play(FadeIn(v, scale=1.2), FadeIn(n), run_time=0.4)
        self.until(26.5)
        self.clear_stage(gr, pile, p, v, n)

    # 5. 26.5-34 南下
    def s5_trip(self):
        mp = asia_map()
        a, m1, m2, b = (place(n) for n in ('baikal', 'beijing', 'yangtze', 'taipei'))
        ca = cold_air(1.1).move_to(a)
        self.say('堆太滿就往南衝，\n大約5天就到台灣！', 'It spills south and arrives in about 5 days', mp, ca)
        day = pill('出發！', RED, 50).move_to([-2.9, STAGE[1] - 3.1, 0])
        self.play(FadeIn(day), self.shiver(ca, 0.8), run_time=0.8)
        trail = VGroup()
        prev = a
        for q, txt, lab, side in [(m1, '約 3 天', '華北', LEFT), (m2, '約 4 天', '長江以南', LEFT), (b, '約 5 天', '台灣', DOWN)]:
            stop = q + RIGHT * 1.15 + UP * (0.7 if lab == '台灣' else 0.3)      # 停在旁邊，不擋地名
            seg = Line(prev, q).set_stroke(BLUE, 10)
            nd = pill(txt, RED, 50).move_to(day)
            pn = pin(q, lab, RED if lab == '台灣' else PURPLE, side)
            self.bring_to_front(ca)
            self.play(Create(seg), ca.animate.move_to(stop).scale(0.88), run_time=0.9)
            self.play(FadeOut(day), FadeIn(nd, scale=1.3), FadeIn(pn), run_time=0.3)
            day, prev = nd, q
            trail.add(seg, pn)
        note = zh('天數為約略值，每次不同', 30, INK).move_to([0, STAGE[1] - 4.25, 0])
        self.play(FadeIn(note), self.shiver(ca, 0.8), run_time=0.8)
        self.until(34)
        self.clear_stage(mp, ca, day, trail, note)

    # 6. 34-41 一路變暖
    def s6_warm(self):
        gy = STAGE[1] - 1.9
        g = VGroup()
        for x, w, c, n in [(-3.2, 2.6, SNOW, '雪地'), (-0.65, 2.5, LAND, '陸地'), (1.7, 2.2, SEA, '海'), (3.65, 1.7, '#FFC890', '台灣')]:
            g.add(Rectangle(width=w, height=1.5).set_fill(c, 1).set_stroke(INK, 5).move_to([x, gy - 0.75, 0]), zh(n, 40, INK).move_to([x, gy - 0.75, 0]))
        t = ValueTracker(0.0)
        self.say('一路被地面和海水加溫，\n來到台灣已經變暖很多！', 'Land and sea warm it up along the way', g)
        ca = cold_air(0.95).move_to([-3.1, gy + 1.45, 0])

        def mix(a, *cols):
            i = min(int(a * 2), 1)
            return interpolate_color(ManimColor(cols[i]), ManimColor(cols[i + 1]), a * 2 - i)

        def upd(m):
            a = t.get_value()
            m.move_to([-3.1 + 6.1 * a, gy + 1.45 + 0.12 * np.sin(a * 12), 0])
            m.body.set_fill(mix(a, COLD, '#D9CCFF', WARM))
        lab = zh('空氣的溫度（示意）', 38, SOFT).move_to([0, STAGE[1] + 3.6, 0])

        def num():
            v = round(-37 + 47 * t.get_value())
            col = mix(t.get_value(), BLUE, PURPLE, ORANGE)
            return zh(f'零下 {-v} 度' if v < 0 else f'{v} 度', 92, col).move_to([0, STAGE[1] + 2.55, 0])
        nb = always_redraw(num)
        hs = VGroup(*[heat(np.array([x, gy + 0.08, 0]), 0.5) for x in (-1.3, -0.1, 1.2, 2.2)])
        self.play(FadeIn(ca), FadeIn(lab), FadeIn(nb), run_time=0.3)
        ca.add_updater(upd)
        self.play(LaggedStart(*[FadeIn(h, shift=UP * 0.25) for h in hs], lag_ratio=0.5), t.animate.set_value(1), run_time=4.0, rate_func=linear)
        ca.clear_updaters()
        ok = pill('還是很冷！', BLUE, 46).move_to([0, gy - 2.1, 0])
        self.play(FadeIn(ok, scale=1.3), run_time=0.35)
        self.until(41)
        self.clear_stage(g, ca, lab, nb, hs, ok)

    # 7. 41-47 寒流的標準
    def s7_level(self):
        h = zh('看台北測站的最低溫', 42, INK).move_to([0, STAGE[1] + 3.6, 0])
        self.say('台北低到10度以下，\n才會叫做「寒流」喔！', 'Taipei must drop to 10°C or below', h)
        rows = VGroup()
        for i, (n, v, c) in enumerate([('大陸冷氣團', '12～14 度', GREEN), ('強烈大陸冷氣團', '10～12 度', BLUE), ('寒流', '10 度以下', PURPLE)]):
            y = STAGE[1] + 2.2 - i * 1.95
            bg = card(7.8, 1.6, c, 0.3).move_to([0, y, 0])
            a = zh(n, 42 if i < 2 else 64, WHITE).move_to([-3.5, y, 0], aligned_edge=LEFT)
            b = zh(v, 42 if i < 2 else 54, YELLOW if i == 2 else WHITE).move_to([3.5, y, 0], aligned_edge=RIGHT)
            r = VGroup(bg, a, b)
            rows.add(r)
            self.play(FadeIn(r, shift=RIGHT * 0.5), run_time=0.45)
            self.wait(0.35)
        m = mascot(0.55, 'wow').move_to([0, STAGE[1] - 3.35, 0])
        self.play(GrowFromCenter(m), Indicate(rows[2], color=None, scale_factor=1.06), run_time=0.8)
        self.play(self.shiver(m, 1.2), run_time=1.2)
        self.until(47)
        self.clear_stage(h, rows, m)

    # 8. 47-52.5 單字卡
    def s8_word(self):
        bx = card(7.6, 3.6, PURPLE, 0.4)
        w = VGroup(zh('今日單字', 36, WHITE), en('cold surge', 92, YELLOW), zh('寒流', 52, WHITE)).arrange(DOWN, buff=0.25).move_to(bx)
        wc = VGroup(bx, w).move_to(STAGE + UP * 1.3)
        self.say('你家現在幾度？\n留言告訴我！', 'How cold is it where you live? Tell me!', wc)
        m = mascot(0.6).next_to(wc, DOWN, buff=0.4).shift(LEFT * 2.6)
        ca = cold_air(0.7).next_to(wc, DOWN, buff=0.45).shift(RIGHT * 2.6)
        disc = zh('影片為簡化說明', 40, INK).move_to([0, STAGE[1] - 3.35, 0])
        self.play(GrowFromCenter(m), GrowFromCenter(ca), FadeIn(disc), run_time=0.45)
        self.play(Rotate(m.electron, TAU, about_point=m[1].get_center()), self.shiver(ca, 1.6), run_time=1.6)
        self.until(52.5)
