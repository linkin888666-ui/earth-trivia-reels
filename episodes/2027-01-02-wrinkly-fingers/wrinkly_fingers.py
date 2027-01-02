"""地球冷知識訓練家：泡澡太久，手指為什麼會皺？（55 秒）
渲染：cd episodes/2027-01-02-wrinkly-fingers
      VLANG=en manim -qh wrinkly_fingers.py WrinklyFingers   # 英文 AI 旁白版（大字英文、小字中文）
      VLANG=zh manim -qh wrinkly_fingers.py WrinklyFingers   # 不配音版（大字中文、小字英文）
旁白：見 voice.py、script.py；配樂：python3 ../../music.py 55 cold
結構：實驗紀錄（實驗一 → 怪線索 → 原理 → 實驗二 → 重做 → 再測 → 觀點）
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, '..', '..', 'manim_kit')]
from trivia_style import *
import trivia_style as kit
from script import LINES, LABELS, VIEW_ZH, VIEW_EN

EN = os.environ.get('VLANG', 'zh') == 'en'


def zh(s, *a, **k):
    """英文版把圖上的標籤換成英文。"""
    return kit.zh(LABELS[s] if EN else s, *a, **k)


def pill(s, *a, **k):
    return kit.pill(LABELS[s] if EN else s, *a, **k)


SKIN, CREASE, WATER, SOFT = '#FFD0AE', '#C9804F', '#6FC3FF', '#6E6880'
SY = STAGE[1]


def P(x, y):
    """圖解區座標：(0, 0) 是圖解區中心。"""
    return np.array([x, SY + y, 0.0])


def finger(c, w=1.9, h=4.4, k=0.0, lines=5):
    """指腹朝前的手指，c 是底邊中點；k 是皺的程度 0 到 1。"""
    r = w / 2
    a = np.linspace(0, PI, 90)
    rad = r * (1 - 0.075 * k * (0.5 - 0.5 * np.cos(a * 18)))
    tip = [np.array([rr * np.cos(t), h - r + rr * np.sin(t), 0]) for t, rr in zip(a, rad)]
    body = Polygon(np.array([r, 0, 0]), *tip, np.array([-r, 0, 0])).set_fill(SKIN, 1).set_stroke(INK, 6)
    g = VGroup(body)
    for i, x in enumerate(np.linspace(-0.62, 0.62, lines) * r):
        top = h - r + np.sqrt(r * r - x * x) * 0.72
        ys = np.linspace(top, top - h * 0.34 * (1 - 0.35 * abs(x) / r), 12)
        pts = [np.array([x + 0.028 * w * np.sin(j * 1.15 + i * 0.5), y, 0]) for j, y in enumerate(ys)]
        g.add(VMobject().set_points_smoothly(pts).set_stroke(CREASE, 9 * w / 1.9, opacity=k))
    g.add(Line([-r * 0.55, h * 0.3, 0], [r * 0.55, h * 0.3, 0]).set_stroke(CREASE, 5, opacity=0.6))
    return g.shift(c)


def live_finger(c, v, **kw):
    return always_redraw(lambda: finger(c, k=v.get_value(), **kw))


def water(c, w, h, op=0.5):
    """一塊水，上緣是波浪；c 是水面中點。"""
    xs = np.linspace(-w / 2, w / 2, 50)
    top = [np.array([x, 0.09 * np.sin(x * 5), 0]) for x in xs]
    return Polygon(*top, np.array([w / 2, -h, 0]), np.array([-w / 2, -h, 0])).set_fill(WATER, op).set_stroke('#2F86D6', 5).shift(c)


def dip(c, w, h):
    """手指泡在水裡：後面深、前面淡，手指不會變灰。"""
    front = water(c, w, h, 0.16)
    front.set_stroke(opacity=0.5)
    return VGroup(water(c, w, h, 0.6)), front


def clock(p, r=0.95):
    g = VGroup(Circle(r).set_fill(WHITE, 1).set_stroke(INK, 7))
    for i in range(12):
        d = np.array([np.sin(TAU * i / 12), np.cos(TAU * i / 12), 0])
        g.add(Line(d * r * 0.78, d * r * 0.9).set_stroke(INK, 5))
    return g.shift(p)


def marble(p, col, r=0.24):
    return VGroup(Circle(r).set_fill(col, 1).set_stroke(INK, 4), Circle(r * 0.25).set_fill(WHITE, 0.85).set_stroke(width=0).shift([-r * 0.35, r * 0.35, 0])).move_to(p)


def lab_tag(s, col=PURPLE):
    return pill(s, col, 46).move_to(P(0, 3.75))


class WrinklyFingers(EpisodeScene):
    TITLE_ZH = 'Why do fingers wrinkle?' if EN else '泡水手指為什麼會皺？'
    TITLE_EN = '泡水手指為什麼會皺？' if EN else 'Why do fingers wrinkle in water?'
    SKY = ('#BFE6F5', '#FFF3DC')
    SPECKLE = 12

    def build(self):
        self.n = 0
        if EN:   # 中文副標放大，兩種語言都看得清楚
            t = self.title[-1]
            t[1].scale_to_fit_height(0.52); t.arrange(DOWN, buff=0.22).move_to(self.title[0])
        self.s1_hook()
        self.s2_soak()
        self.s3_clue()
        self.s4_vessel()
        self.s5_marbles()
        self.s6_repeat()
        self.s7_grip()
        self.s8_view()
        self.s9_end()

    def say(self, zs, es, *enter):
        """英文版：字幕照旁白原文，英文大字在上，中文小字在下。"""
        if not EN:
            return super().say(zs, es, *enter)
        cap = LINES[self.n][3]; self.n += 1
        el = VGroup(*[fit(en(l, 44, WHITE), 7.8) for l in cap.split('\n')]).arrange(DOWN, buff=0.1)
        cl = fit(kit.zh(zs.replace('\n', ''), 34, YELLOW), 7.8)
        txt = VGroup(el, cl).arrange(DOWN, buff=0.2)
        box = RoundedRectangle(corner_radius=0.35, width=8.4, height=txt.height + 0.6).set_fill(INK, 0.9).set_stroke(width=0)
        new = VGroup(box, txt.move_to(box)).move_to(UP * SUB_Y)
        if new.get_bottom()[1] < -7.25:
            new.shift(UP * (-7.25 - new.get_bottom()[1]))
        if self.sub is None:
            self.add(*enter, new)
        else:
            out = [FadeOut(self.sub, run_time=0.2)] + ([FadeOut(self.leaving, run_time=0.25)] if self.leaving else [])
            self.play(*out, FadeIn(new, scale=0.9), *[FadeIn(m) for m in enter], run_time=0.35)
        self.sub, self.leaving = new, None

    # 1. 0-5.5 鉤子：大手指在水裡變皺
    def s1_hook(self):
        v = ValueTracker(0.35)
        f = live_finger(P(0, -3.6), v, w=3.3, h=6.3)
        wb, w = dip(P(0, 1.3), 9.4, 5.1)
        bub = VGroup(*[Circle(r).set_fill(WHITE, 0.55).set_stroke(WHITE, 4).move_to(P(x, y)) for x, y, r in ((-3.4, -2.6, 0.2), (-2.6, -1.2, 0.13), (2.7, -2.9, 0.16), (3.5, -1.4, 0.22), (-3.3, 0.1, 0.15), (2.9, 0.2, 0.12))])
        self.say('手指泡皺，不只是吸了水，\n是神經下的命令！', "It's not just soggy skin: nerves order it!", wb, f, w, bub)
        self.play(v.animate.set_value(1), bub.animate.shift(UP * 0.6), w.animate(rate_func=wiggle).shift(RIGHT * 0.12), run_time=1.4)
        t = pill('皺！', RED, 64).move_to(P(2.9, 2.7)).rotate(-0.12)
        z = VGroup(*[bolt_icon(P(x, 2.4), 0.8) for x in (-3.2,)])
        self.play(FadeIn(t, scale=1.6), FadeIn(z, scale=0.4), run_time=0.3)
        self.play(Rotate(t, 0.12, rate_func=wiggle), z.animate(rate_func=there_and_back).scale(1.25), bub.animate.shift(UP * 0.4), run_time=1.3)
        self.until(5.5)
        self.clear_stage(wb, f, w, bub, t, z)

    # 2. 5.5-12.5 實驗一
    def s2_soak(self):
        v = ValueTracker(0)
        tag = lab_tag('實驗一')
        f1, f2 = live_finger(P(-2.3, -2.6), v), finger(P(2.3, -2.6))
        wb, w = dip(P(-2.3, 1.1), 3.4, 4.2)
        glass = VMobject().set_points_as_corners([P(-4.05, 1.9), P(-4.05, -3.1), P(-0.55, -3.1), P(-0.55, 1.9)]).set_stroke(INK, 8)
        glass2 = glass.copy().shift(RIGHT * 4.6)
        ck = clock(P(0, 2.25), 0.72)
        m = ValueTracker(0)
        hand_ = always_redraw(lambda: Line(P(0, 2.25), P(0, 2.25) + 0.55 * np.array([np.sin(TAU * m.get_value() / 60), np.cos(TAU * m.get_value() / 60), 0])).set_stroke(RED, 9))
        self.say('一隻泡溫水，一隻不泡，\n等 30 分鐘…', 'One soaks in warm water, one stays dry', tag, wb, f1, f2, w, glass, glass2, ck, hand_)
        self.play(m.animate.set_value(30), v.animate.set_value(1), run_time=2.9, rate_func=linear)
        mn = pill('30 分鐘', RED, 34).move_to(P(0, 1.15))
        self.play(FadeIn(mn, scale=1.3), run_time=0.25)
        self.until(9.2)
        self.say('只有泡水的變皺！\n是皮膚吸水變胖嗎？', 'Only the wet one wrinkles. Is it swelling?')
        a, b = pill('皺了', RED, 46).move_to(P(-2.3, -3.1)), pill('沒皺', GREEN, 46).move_to(P(2.3, -3.1))
        self.play(FadeIn(a, scale=1.4), FadeIn(b, scale=1.4), run_time=0.3)
        self.play(self.shiver(a, 0.8, 0.05), run_time=0.8)
        self.until(12.5)
        self.clear_stage(tag, wb, f1, f2, w, glass, glass2, ck, hand_, mn, a, b)

    # 3. 12.5-18.5 怪線索
    def s3_clue(self):
        tag = lab_tag('怪線索！', ORANGE)
        v = ValueTracker(0)
        f1, f2 = live_finger(P(-2.2, -2.5), v, w=2.1, h=4.9), finger(P(2.2, -2.5), w=2.1, h=4.9)
        wb, w = dip(P(0, 1.6), 9.4, 4.7)
        n1 = Line(P(-2.2, -2.45), P(-2.2, 1.0)).set_stroke(YELLOW, 13)
        n2 = VGroup(Line(P(2.2, -2.45), P(2.2, -1.35)), Line(P(2.2, -0.75), P(2.2, 1.0))).set_stroke(GREY, 13)
        x = VGroup(Line(P(1.85, -1.4), P(2.55, -0.7)), Line(P(2.55, -1.4), P(1.85, -0.7))).set_stroke(RED, 14)
        la, lb = pill('神經正常', '#C98A00', 40).move_to(P(-2.2, -3.1)), pill('神經受傷', SOFT, 40).move_to(P(2.2, -3.1))
        self.say('醫生早就發現：神經受傷的\n手指，泡水可能不會皺！', 'Fingers with nerve damage may not wrinkle!', tag, wb, f1, f2, w, n1, n2, x, la, lb)
        sig = Dot(P(-2.2, -2.3), radius=0.2, color=WHITE).set_stroke(ORANGE, 6)
        for k in (0.5, 1.0):
            self.play(sig.animate.move_to(P(-2.2, 1.0)), v.animate.set_value(k), run_time=0.85)
            sig.move_to(P(-2.2, -2.3))
        self.remove(sig)
        t = pill('所以是身體自己弄皺的！', PURPLE, 50).move_to(P(0, 3.6))
        self.play(FadeOut(tag), FadeIn(t, scale=1.3), run_time=0.3)
        self.until(18.5)
        self.clear_stage(wb, f1, f2, w, n1, n2, x, la, lb, t)

    # 4. 18.5-27.5 皮膚切面
    def s4_vessel(self):
        v = ValueTracker(0)
        xs = np.linspace(-4.6, 4.6, 120)
        surf = lambda k: 1.0 - 0.55 * k + 0.42 * k * np.cos(xs * 3.4)

        def skin():
            k = v.get_value()
            top = [P(x, y) for x, y in zip(xs, surf(k))]
            low = [P(x, y - 0.75) for x, y in zip(xs, surf(k))]
            flesh = Polygon(*top, P(4.6, -3.3), P(-4.6, -3.3)).set_fill('#FFB9A3', 1).set_stroke(width=0)
            outer = Polygon(*top, *low[::-1]).set_fill(SKIN, 1).set_stroke(INK, 5)
            return VGroup(flesh, outer)

        def vessels():
            k, g = v.get_value(), VGroup()
            for y, ph in ((-1.25, 0), (-2.45, 1.5)):
                pts = [P(x, y + 0.16 * np.sin(x * 1.6 + ph)) for x in np.linspace(-4.7, 4.7, 24)]
                for col, wd in ((INK, 82 - 52 * k), (RED, 70 - 52 * k)):
                    g.add(VMobject().set_points_smoothly(pts).set_stroke(col, wd))
            return g
        sk, vs = always_redraw(skin), always_redraw(vessels)
        wt = water(P(0, 2.7), 9.4, 2.6, 0.5)
        l1 = pill('皮膚', '#D9814A', 36).move_to(P(-3.3, 0.62))
        l2 = pill('血管', '#B3202F', 36).move_to(P(-3.05, -1.85))
        tag = lab_tag('放大看手指裡面')
        self.say('神經一下令，\n皮膚下的血管就縮小', 'Nerves tell blood vessels to shrink', wt, sk, vs, l1, l2, tag)
        zs = VGroup(*[bolt_icon(P(x, -1.85), 0.75) for x in (-0.9, 1.2, 3.3)])
        self.play(LaggedStart(*[FadeIn(z, scale=0.3) for z in zs], lag_ratio=0.3), run_time=0.7)
        ar = VGroup(*[Arrow(P(x, y), P(x, y2), buff=0, stroke_width=10, color=WHITE) for x in (-1.9, 0.2, 2.3) for y, y2 in ((-0.35, -0.95),)])
        self.play(v.animate.set_value(0.35), FadeIn(ar), run_time=1.6)
        self.until(22.7)
        self.say('裡面變瘦，皮膚沒變小，\n就凹成一條條皺紋！', 'Less volume inside, so the skin folds!')
        self.play(v.animate.set_value(1), FadeOut(ar), FadeOut(zs), l1.animate.shift(DOWN * 0.45), run_time=1.6)
        t = pill('皺紋出現！', RED, 50).move_to(P(1.6, 2.1))
        self.play(FadeIn(t, scale=1.4), run_time=0.3)
        self.play(Rotate(t, 0.07, rate_func=wiggle), run_time=1.0)
        self.until(27.5)
        self.clear_stage(wt, sk, vs, l1, l2, tag, t)

    def lane(self, y, name, col, k):
        """一條賽道：左邊水盆、右邊盒子、彈珠和手指。"""
        bg = card(8.3, 2.75, WHITE, 0.3).move_to(P(0, y))
        tub = water(P(-2.5, y + 0.05), 2.6, 1.1, 0.7)
        box = VMobject().set_points_as_corners([P(1.7, y + 0.2), P(1.7, y - 1.05), P(3.7, y - 1.05), P(3.7, y + 0.2)]).set_stroke(INK, 8)
        f = finger(ORIGIN, w=0.62, h=1.2, k=k, lines=3).rotate(PI, about_point=ORIGIN)
        return bg, tub, box, f, pill(name, col, 36).move_to(P(-4.0, y + 0.95), aligned_edge=LEFT)

    # 5. 27.5-34 實驗二：撿彈珠
    def s5_marbles(self):
        tag = lab_tag('實驗二')
        cols = (RED, GREEN, YELLOW, PURPLE, ORANGE)
        prog = ValueTracker(0)
        parts, movers = VGroup(tag), []
        for y, nm, c, k, sp in ((1.65, '皺手指', RED, 1, 1.12), (-1.5, '沒皺的手指', BLUE, 0, 1.0)):
            bg, tub, box, f, lb = self.lane(y, nm, c, k)
            ms = VGroup(*[marble(P(-3.3 + 0.42 * i, y - 0.72), col) for i, col in enumerate(cols)])
            parts.add(bg, tub, box, ms, f, lb)
            starts = [m.get_center() for m in ms]

            def upd(_, ms=ms, f=f, y=y, sp=sp, starts=starts):
                t = min(prog.get_value() * sp, 4.999)
                i, u = int(t), t - int(t)
                for j, m in enumerate(ms):
                    end = P(2.05 + 0.32 * j, y - 0.78)
                    if j < i:
                        m.move_to(end)
                    elif j == i:
                        q = min(u / 0.65, 1)
                        m.move_to(starts[j] + (end - starts[j]) * q + UP * 0.75 * np.sin(PI * q))
                cur = ms[i].get_center() if u < 0.65 or i == 4 else P(2.05 + 0.32 * i, y - 0.78) + (starts[min(i + 1, 4)] - P(2.05 + 0.32 * i, y - 0.78)) * (u - 0.65) / 0.35 + UP * 0.6 * np.sin(PI * (u - 0.65) / 0.35)
                f.move_to(cur + UP * 0.78)
            ms.add_updater(upd); upd(ms)
            movers.append(ms)
        self.say('比賽撿水裡的彈珠，\n皺手指快了 12%！', 'Wet marbles: wrinkled fingers 12% faster!', *parts)
        self.play(prog.animate.set_value(4.46), run_time=4.0, rate_func=linear)
        t = pill('快 12%！', RED, 58).move_to(P(0, 1.6))
        self.play(FadeIn(t, scale=1.5), run_time=0.3)
        src = zh('2013 年　英國新堡大學', 34, SOFT).move_to(P(0, -3.35))
        self.play(FadeIn(src), Rotate(t, 0.08, rate_func=wiggle), run_time=0.8)
        self.until(34)
        for m in movers:
            m.clear_updaters()
        self.clear_stage(parts, t, src)

    def bars(self, data, base=-2.4):
        g = VGroup(Line(P(-4.1, base), P(4.1, base)).set_stroke(INK, 7))
        for x, h, col, nm in data:
            b = Rectangle(width=1.7, height=h).set_fill(col, 1).set_stroke(INK, 5)
            g.add(b.move_to(P(x, base + h / 2)), fit(zh(nm, 38, INK), 2.6).move_to(P(x, base - 0.45)))
        return g

    # 6. 34-39.5 重做
    def s6_repeat(self):
        tag = lab_tag('重做一次', ORANGE)
        g = self.bars(((-1.9, 3.3, RED, '皺手指'), (1.9, 3.3, BLUE, '沒皺的手指')))
        eq = zh('≈', 110, INK).move_to(P(0, -0.7))
        self.say('但德國找 40 人重做，\n皺手指沒有比較快！', 'But a repeat with 40 people found no boost!', tag, g[0], g[2], g[4])
        self.play(GrowFromEdge(g[1], DOWN), GrowFromEdge(g[3], DOWN), run_time=1.2)
        self.play(FadeIn(eq, scale=1.5), run_time=0.3)
        m = mascot(0.5, 'wow').move_to(P(0, 1.15))
        t = pill('咦？結果不一樣', PURPLE, 50).move_to(P(0, 2.55))
        self.play(FadeIn(m, scale=0.5), FadeIn(t, scale=1.3), run_time=0.35)
        s = zh('2014 年　長條圖為示意', 32, SOFT).move_to(P(0, -3.45))
        self.play(FadeIn(s), Rotate(m, 0.25, rate_func=wiggle), run_time=1.0)
        self.until(39.5)
        self.clear_stage(tag, g, eq, m, t, s)

    # 7. 39.5-45 再測握力
    def s7_grip(self):
        tag = lab_tag('再測 500 多人')
        g = self.bars(((-2.7, 2.6, GREEN, '乾手指'), (0, 4.1, BLUE, '濕手指'), (2.7, 2.8, RED, '濕又皺')))
        self.say('抓濕的東西時，皺手指\n比沒皺的更省力！', 'Wrinkled fingers need less grip when wet', tag, g[0], g[2], g[4], g[6])
        self.play(*[GrowFromEdge(g[i], DOWN) for i in (1, 3, 5)], run_time=1.3)
        h = zh('要用的握力', 40, INK).move_to(P(-2.7, 2.5))
        t = pill('省力！', RED, 50).move_to(P(2.7, 1.3))
        self.play(FadeIn(h), FadeIn(t, scale=1.4), run_time=0.3)
        s = zh('2021 年　長條圖為示意', 32, SOFT).move_to(P(0, -3.45))
        self.play(FadeIn(s), Rotate(t, 0.1, rate_func=wiggle), run_time=1.0)
        self.until(45)
        self.clear_stage(tag, g, h, t, s)

    # 8. 45-50 使用者自己的觀點
    def s8_view(self):
        m = mascot(1.15).move_to(P(0, -1.5))
        bub = pill('我的觀點', ORANGE, 58).move_to(P(0, 2.4))
        f1, f2 = finger(P(-3.3, -3.2), w=1.1, h=2.9, k=1), finger(P(3.3, -3.2), w=1.1, h=2.9, k=1)
        self.say(VIEW_ZH, VIEW_EN, m, bub, f1, f2)
        self.play(Rotate(m, 0.2, rate_func=wiggle), run_time=1.4)
        self.play(f1.animate(rate_func=there_and_back).shift(UP * 0.35), f2.animate(rate_func=there_and_back).shift(UP * 0.35), run_time=1.0)
        self.until(50)
        self.clear_stage(m, bub, f1, f2)

    # 9. 50-55 結尾，畫面接回開頭的水中手指
    def s9_end(self):
        f = finger(P(0, -3.0), w=2.0, h=4.3, k=1)
        wb, w = dip(P(0, 0.4), 9.4, 3.6)
        a, b = pill('抓得更牢', RED, 46).move_to(P(-2.2, 2.6)), pill('只是副作用', BLUE, 46).move_to(P(2.05, 2.6))
        bg = card(6.0, 0.8, WHITE, 0.25).move_to(P(0, -3.5))
        d = VGroup(bg, fit(zh('影片為簡化說明', 38, INK), 5.5).move_to(bg))
        self.say('科學家還在吵！\n你覺得是哪一個？', 'Better grip or just a side effect?', wb, f, w, a, b, d)
        for p in (a, b, a, b):
            self.play(p.animate(rate_func=there_and_back).scale(1.15), run_time=0.8)
        self.until(55)


def bolt_icon(p, s=1.0):
    """神經訊號的小閃電。"""
    q = [(0.15, 0.7), (-0.4, -0.08), (-0.03, -0.08), (-0.18, -0.7), (0.42, 0.16), (0.04, 0.16), (0.35, 0.7)]
    return Polygon(*[np.array([x, y, 0]) for x, y in q]).set_fill(YELLOW, 1).set_stroke(INK, 5).scale(s).move_to(p)
