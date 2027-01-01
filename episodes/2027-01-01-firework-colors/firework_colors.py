"""地球冷知識訓練家：煙火的顏色是金屬給的（猜謎破解，中文旁白版／英文旁白版）
渲染：cd episodes/2027-01-01-firework-colors
      VLANG=zh manim -qh firework_colors.py FireworkColors   # 或 VLANG=en
時間由 script.py 和 timing_<語言>.json（每句旁白秒數，voice.py 產生）決定。
結構：三題「看東西猜顏色」＋魔王題，答對的顏色一格一格亮起來。
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, '..', '..', 'manim_kit')]
from trivia_style import *
from script import LINES

EN = os.environ.get('VLANG', 'zh') == 'en'
VIEW = os.environ.get('VIEW', '')      # 使用者的觀點（原話）；空白就顯示待補
DUR = json.load(open(os.path.join(HERE, f'timing_{"en" if EN else "zh"}.json')))
SY = STAGE[1]
CY, CG, CR, CB, CP = '#FFC21F', '#2FD873', '#FF4055', '#3D7BFF', '#B45CFF'
T = lambda z, e: e if EN else z


def P(x, y):
    return np.array([x, SY + y, 0.0])


def boom(p, r, col, n=16, seed=0):
    """一朵煙火：放射光條加光點。"""
    rng = np.random.default_rng(seed)
    g = VGroup()
    for i in range(n):
        a = TAU * i / n
        d = np.array([np.cos(a), np.sin(a), 0])
        k = (1 if i % 2 else 0.74) * rng.uniform(0.93, 1.05)
        for f, w, o in ((1, 13, 0.3), (1, 6, 1)):
            g.add(Line(p + d * r * 0.25, p + d * r * k * 0.86).set_stroke(col, w, o))
        g.add(Dot(p + d * r * k, radius=0.06 * r ** 0.5 + 0.03, color=WHITE if i % 2 else col))
    g.add(Dot(p, radius=0.12 * r, color=WHITE))
    return g


def salt():
    b = Polygon([-0.9, -1.3, 0], [0.9, -1.3, 0], [0.65, 0.7, 0], [-0.65, 0.7, 0])
    s = Polygon([-0.84, -1.2, 0], [0.84, -1.2, 0], [0.72, 0, 0], [-0.72, 0, 0]).set_fill(WHITE, 1).set_stroke(width=0)
    cap = RoundedRectangle(corner_radius=0.2, width=1.5, height=0.65).set_fill('#B9C3D6', 1).set_stroke(INK, 5).move_to([0, 0.95, 0])
    return VGroup(sticker(b, '#CFEBFF', 0.04), s, cap, *[Dot([x, 1.05, 0], radius=0.06, color=INK) for x in (-0.35, 0, 0.35)],
                  zh(T('鹽', 'SALT'), 56 if not EN else 38, INK).move_to([0, -0.62, 0]))


def xray():
    """X 光片：肋骨、胃，和一杯白色的鋇劑。"""
    f = card(2.7, 3.0, '#16243F', 0.2)
    ribs = VGroup(*[Arc(radius=0.75, start_angle=a, angle=1.9, arc_center=[0, 0.95 - 0.36 * i, 0]).stretch(0.5, 1).set_stroke('#7FA3CF', 7)
                    for i in range(3) for a in (0.25 + PI, 1.0 + PI)])
    spine = Line([0, 1.25, 0], [0, -1.25, 0]).set_stroke('#7FA3CF', 9)
    st = VMobject().set_points_smoothly([np.array(q + [0]) for q in ([0.1, 0.15], [0.62, 0.2], [0.72, -0.4], [0.3, -0.85], [-0.3, -0.75], [-0.1, -0.5], [0.22, -0.35], [0.1, 0.15])]).set_fill(WHITE, 1).set_stroke('#DDEBFF', 3)
    cup = VGroup(Polygon([-0.5, -0.75, 0], [0.5, -0.75, 0], [0.65, 0.75, 0], [-0.65, 0.75, 0]).set_fill('#CFEBFF', 1).set_stroke(INK, 5),
                 Polygon([-0.46, -0.68, 0], [0.46, -0.68, 0], [0.58, 0.42, 0], [-0.58, 0.42, 0]).set_fill(WHITE, 1).set_stroke(width=0)).move_to([2.0, -0.7, 0])
    return VGroup(f, spine, ribs, st, cup).move_to(ORIGIN)


def glow():
    """會發光的星星月亮貼紙。"""
    moon = Difference(Circle(0.95), Circle(0.85).shift(RIGHT * 0.5 + UP * 0.2)).set_fill('#C9FF9A', 1).set_stroke(WHITE, 6).shift(LEFT * 0.9)
    g = VGroup(card(3.9, 2.7, '#2B2B57', 0.25), moon)
    for x, y, r in ((0.75, 0.55, 0.5), (1.3, -0.5, 0.34), (0.3, -0.7, 0.28)):
        g.add(Star(5, outer_radius=r, inner_radius=r * 0.5).set_fill('#C9FF9A', 1).set_stroke(WHITE, 5).move_to([x, y, 0]))
    return g


def wire():
    """剝開外皮的銅線。"""
    g = VGroup(RoundedRectangle(corner_radius=0.25, width=2.3, height=0.95).set_fill('#3A3F55', 1).set_stroke(WHITE, 6).move_to([-1.0, 0, 0]))
    for i, y in enumerate((-0.27, -0.09, 0.09, 0.27)):
        g.add(VMobject().set_points_smoothly([np.array([x, y * (1 + 0.55 * max(0, x)), 0]) for x in (0.1, 0.7, 1.3, 1.9)]).set_stroke('#E08A4A', 15))
        g.add(VMobject().set_points_smoothly([np.array([x, y * (1 + 0.55 * max(0, x)) + 0.03, 0]) for x in (0.15, 0.7, 1.3, 1.85)]).set_stroke('#FFC79A', 4))
    return g


class FireworkColors(EpisodeScene):
    TITLE_ZH = "Fireworks: guess the color!" if EN else '猜猜煙火什麼顏色？'
    TITLE_EN = '煙火的顏色怎麼來？' if EN else 'Guess the firework color!'
    SKY = ('#120E3A', '#3A2A78')

    def line(self, i, *enter):
        """播第 i 句：換字幕並回傳這句該結束的時間。旁白在換字幕開始時起音。"""
        _, zs, _, es, _, gap = next(l for l in LINES if l[0] == i)
        if i == 'view' and VIEW:
            zs = VIEW.split('|')[0]; es = VIEW.split('|')[1]
        t0 = self.renderer.time
        self.marks[i] = round(t0, 3)
        if EN:
            self.say_en(es, zs, *enter)
        else:
            ls, one = es.split('\n'), ' '.join(es.split())
            two = ls[0] + '\n' + ' '.join(ls[1:])
            if len(ls) == 3 and max(map(len, two.split('\n'))) > 46:
                two = ' '.join(ls[:2]) + '\n' + ls[2]
            self.say(zs, one if len(one) <= 46 else two, *enter)
            self.lift(self.sub)
        self.end = t0 + 0.1 + DUR[i] + gap
        return t0 + 0.1 + DUR[i]

    def lift(self, s):
        """字幕三行以上時往上移，不蓋住頻道名。"""
        if s.get_bottom()[1] < -7.25:
            s.shift(UP * (-7.25 - s.get_bottom()[1]))

    def say_en(self, es, zs, *enter):
        """英文版：英文大字在上，中文小字在下。"""
        el = VGroup(*[fit(en(l, 46, WHITE), 7.8) for l in es.split('\n')]).arrange(DOWN, buff=0.1)
        zl = VGroup(*[fit(zh(l, 32, YELLOW), 7.8) for l in wrap_lines(zs.replace('\n', ''), 28)]).arrange(DOWN, buff=0.06)
        txt = VGroup(el, zl).arrange(DOWN, buff=0.2)
        box = RoundedRectangle(corner_radius=0.35, width=8.4, height=txt.height + 0.6).set_fill(INK, 0.9).set_stroke(width=0)
        new = VGroup(box, txt.move_to(box)).move_to(UP * SUB_Y)
        self.lift(new)
        if self.sub is None:
            self.add(*enter, new)
        else:
            out = [FadeOut(self.sub, run_time=0.2)] + ([FadeOut(self.leaving, run_time=0.25)] if self.leaving else [])
            self.play(*out, FadeIn(new, scale=0.9), *[FadeIn(m) for m in enter], run_time=0.35)
        self.sub, self.leaving = new, None

    def build(self):
        self.marks = {}
        rng = np.random.default_rng(11)
        stars = VGroup(*[Dot([rng.uniform(-4.4, 4.4), rng.uniform(-4, 5), 0], radius=rng.uniform(0.015, 0.045), color=WHITE).set_opacity(0.6) for _ in range(70)])
        self.add(stars); self.bring_to_back(stars); self.bring_to_back(self.mobjects[1])
        if EN:   # 英文版的中文副標放大，兩種語言都看得清楚
            t = self.title[-1]
            t[1].scale_to_fit_height(0.52); t.arrange(DOWN, buff=0.22).move_to(self.title[0])
        self.remove(self.title); self.add(self.title)
        self.intro(); self.quiz(); self.why(); self.boss(); self.finish()
        json.dump({'marks': self.marks, 'total': round(self.renderer.time, 3)}, open(os.path.join(HERE, f'marks_{"en" if EN else "zh"}.json'), 'w'))

    def intro(self):
        fs = VGroup(boom(P(0, 1.2), 2.6, CR, 20, 1), boom(P(-2.7, -1.6), 1.45, CY, 14, 2), boom(P(2.7, -1.5), 1.45, CG, 14, 3))
        self.line('hook', fs)
        self.play(*[f.animate.scale(1.16) for f in fs], run_time=0.7, rate_func=there_and_back)
        tags = VGroup(*[pill(T(z, e), c, 40).move_to(p) for z, e, c, p in (('鍶', 'Sr', CR, P(0, 1.2)), ('鈉', 'Na', '#D98E00', P(-2.7, -1.6)), ('鋇', 'Ba', '#149A4B', P(2.7, -1.5)))])
        qs = VGroup(*[pill('?', PURPLE, 56).move_to(t) for t in tags])   # 不先爆答案，只放問號
        self.play(LaggedStart(*[FadeIn(q, scale=0.3) for q in qs], lag_ratio=0.25), run_time=0.7)
        self.play(*[Rotate(f, 0.12, rate_func=wiggle) for f in fs], run_time=0.9)
        self.until(self.end)
        self.clear_stage(fs, qs)
        # 四格計分板，之後一直留在畫面上
        self.slots = VGroup(*[Circle(0.42).set_fill('#241C57', 1).set_stroke(WHITE, 5) for _ in range(4)]).arrange(RIGHT, buff=0.75).move_to(P(0, 3.6))
        self.qm = VGroup(*[zh('?', 40, WHITE).move_to(s) for s in self.slots])
        m = mascot(1.05, 'wow').move_to(P(0, 0.2))
        obs = VGroup(salt().scale(0.6).move_to(P(-3.0, 1.0)), glow().scale(0.45).move_to(P(3.0, 1.1)), xray().scale(0.42).move_to(P(-2.9, -1.9)), wire().scale(0.6).move_to(P(2.9, -1.9)))
        self.line('rule', self.slots, self.qm, m, obs)
        self.play(LaggedStart(*[o.animate(rate_func=there_and_back).scale(1.25) for o in obs], lag_ratio=0.35), run_time=2.0)
        self.play(Rotate(m, 0.15, rate_func=wiggle), run_time=0.8)
        self.until(self.end)
        self.clear_stage(m, obs)

    def score(self, i, col):
        self.play(self.slots[i].animate(rate_func=linear).set_fill(col, 1), FadeOut(self.qm[i]), Flash(self.slots[i], color=col, line_length=0.25, flash_radius=0.55), run_time=0.4)

    def quiz(self):
        data = (('q1', 'a1', salt, 1.5, T('鈉', 'Sodium'), 'Na', CY), ('q2', 'a2', xray, 1.25, T('鋇', 'Barium'), 'Ba', CG), ('q3', 'a3', glow, 1.25, T('鍶', 'Strontium'), 'Sr', CR))
        for i, (q, a, fn, sc, name, sym, col) in enumerate(data):
            ob = fn().scale(sc).move_to(P(0, 0.55))
            tag = pill(f'{name} {sym}', PURPLE, 54).move_to(P(0, -2.55))
            te = self.line(q, ob, tag)
            self.play(ob.animate(rate_func=there_and_back).scale(1.08), run_time=0.9)
            self.until(te - 0.1)
            # 倒數 3 2 1
            step = (self.end - self.renderer.time) / 3
            for n in '321':
                c = VGroup(Circle(0.62).set_fill(ORANGE, 1).set_stroke(WHITE, 7), zh(n, 64, WHITE)).move_to(P(3.3, 2.2))
                c[1].move_to(c[0])
                self.add(c)
                self.play(c.animate(rate_func=rate_functions.ease_out_cubic).scale(0.8), run_time=step)
                self.remove(c)
            self.clear_stage(ob)
            tag.clear_updaters()
            f = boom(P(0, 0.6), 2.15, col, 22, 20 + i)
            self.line(a, f)
            self.play(f.animate(rate_func=there_and_back).scale(1.12), run_time=0.45)
            self.score(i, col)
            keep = [f, tag]
            if a == 'a1':
                lamp = VGroup(Line([0, -1.7, 0], [0, 1.3, 0]).set_stroke('#8D93AB', 16), Line([0, 1.25, 0], [-0.95, 1.5, 0]).set_stroke('#8D93AB', 12),
                              Polygon([-1.25, 1.35, 0], [-0.75, 1.35, 0], [0.1, -1.7, 0], [-1.9, -1.7, 0]).set_fill(CY, 0.35).set_stroke(width=0),
                              RoundedRectangle(corner_radius=0.12, width=0.75, height=0.3).set_fill(CY, 1).set_stroke(WHITE, 5).move_to([-1.0, 1.45, 0]))
                lamp.move_to(P(2.6, -0.2))
                self.play(f.animate.scale(0.8).move_to(P(-1.7, 0.45)), FadeIn(lamp, shift=LEFT * 0.4), run_time=0.5)
                self.play(lamp[2].animate(rate_func=there_and_back).set_fill(CY, 0.7), run_time=0.9)
                keep.append(lamp)
            self.until(self.end)
            self.clear_stage(*keep)

    def atom(self, c, col, r2, s=1.0):
        core = VGroup(Circle(0.42 * s).set_fill(col, 1).set_stroke(WHITE, 5))
        rings = VGroup(*[Circle(r * s).set_stroke('#A79BE8', 5) for r in (0.95, r2)])
        return VGroup(rings, core).move_to(c)

    def why(self):
        c = P(0, 0.35)
        at = self.atom(c, ORANGE, 2.3)
        lo, hi = c + UP * 0.95, c + UP * 2.3
        e = VGroup(Circle(0.24).set_fill(BLUE, 1).set_stroke(WHITE, 4), Line(LEFT * 0.12, RIGHT * 0.12).set_stroke(WHITE, 6)).move_to(lo)
        lab = pill(T('電子', 'electron'), BLUE, 38).move_to(P(-1.9, 1.5))
        hs = VGroup(*[heat(P(x, -2.9), 0.9, '#FF7A3D') for x in (-1.6, -0.55, 0.55, 1.6)])
        ht = pill(T('加熱', 'heat'), RED, 40).move_to(P(3.2, -2.4))
        te = self.line('why1', at, e, lab, hs, ht)
        n = 2
        each = max(1.2, (self.end - self.renderer.time - 0.15) / n)
        for k in range(n):
            self.play(e.animate(rate_func=rate_functions.ease_out_cubic).move_to(hi), hs.animate(rate_func=there_and_back).shift(UP * 0.2), run_time=each * 0.42)
            ph = VGroup(*[VMobject().set_points_smoothly([c + UP * 1.6 + np.array([sg * (0.7 + t * 2.4), 0.16 * np.sin(t * 5 * PI), 0]) for t in np.linspace(0, 1, 30)]).set_stroke(CY, 11) for sg in (1,)])
            self.play(e.animate(rate_func=rate_functions.ease_in_cubic).move_to(lo), run_time=each * 0.23)
            self.play(Create(ph), run_time=each * 0.2)
            self.play(FadeOut(ph), run_time=each * 0.12)
        self.until(self.end)
        self.clear_stage(at, e, lab, hs, ht)
        g, es, lights = VGroup(), VGroup(), VGroup()
        for x, col, r2, nm in ((-2.9, CR, 1.35, T('鍶', 'Sr')), (0, CY, 1.65, T('鈉', 'Na')), (2.9, CG, 1.9, T('鋇', 'Ba'))):
            p = P(x, 0.7)
            s = 0.68
            a = self.atom(p, col, r2, s)
            g.add(a, pill(nm, INK, 40).move_to(P(x, -2.2)))
            es.add(Dot(p + UP * 0.95 * s, radius=0.17, color=BLUE).set_stroke(WHITE, 4))
            lights.add(boom(P(x, -1.2), 0.62, col, 12, 5))
        self.line('why2', g, es)
        self.play(*[e_.animate.shift(UP * (r2 - 0.95) * 0.68) for e_, r2 in zip(es, (1.35, 1.65, 1.9))], run_time=0.8)
        self.play(*[e_.animate.shift(DOWN * (r2 - 0.95) * 0.68) for e_, r2 in zip(es, (1.35, 1.65, 1.9))], run_time=0.4)
        self.play(*[FadeIn(l, scale=0.2) for l in lights], run_time=0.4)
        self.play(*[l.animate(rate_func=there_and_back).scale(1.2) for l in lights], run_time=0.7)
        self.until(self.end)
        self.clear_stage(g, es, lights)

    def boss(self):
        w = wire().scale(1.15).move_to(P(0, 1.9))
        crown = pill(T('魔王題！', 'BOSS ROUND'), RED, 54).move_to(P(0, -2.6))
        tag = pill(T('銅 Cu', 'Copper Cu'), PURPLE, 54).move_to(P(0, 0.1))
        te = self.line('boss', w, tag, crown)
        self.play(self.shiver(w, 0.8, 0.04), run_time=0.8)
        f = boom(P(0, 0.05), 1.95, CB, 22, 40)
        self.play(w.animate.scale(0.55).move_to(P(-2.9, 2.5)), tag.animate.scale(0.75).move_to(P(2.8, 2.5)), FadeIn(f, scale=0.2), run_time=0.6)
        self.score(3, CB)
        self.until(self.end)
        self.clear_stage(w, crown, tag, f)
        # 溫度計：太熱、剛好、太暗
        tube = RoundedRectangle(corner_radius=0.32, width=0.75, height=5.0).set_fill('#E9E4FF', 1).set_stroke(WHITE, 7).move_to(P(-3.2, 0.1))
        zones = VGroup(*[Rectangle(width=0.5, height=1.45).set_fill(c, 1).set_stroke(width=0).move_to(P(-3.2, y)) for c, y in ((RED, 1.6), (CB, 0.1), ('#6E6A94', -1.4))])
        rows = VGroup()
        for y, tx, col in ((1.75, T('太熱：褪成白色', 'Too hot: pale'), RED), (0.1, T('剛剛好：漂亮的藍', 'Just right: blue'), CB), (-1.55, T('不夠熱：太暗', 'Too cool: dim'), '#6E6A94')):
            rows.add(fit(pill(tx, col, 40), 4.0).move_to(P(2.3, y)))
        fs = VGroup(boom(P(-0.85, 1.75), 0.8, '#E6E9FF', 14, 1), boom(P(-0.85, 0.1), 0.8, CB, 14, 2), boom(P(-0.85, -1.55), 0.8, CB, 14, 3).set_opacity(0.28))
        ptr = Triangle().scale(0.3).rotate(PI / 2).set_fill(YELLOW, 1).set_stroke(WHITE, 5)
        ptr.move_to(P(-2.35, 0.1))
        te = self.line('hot', tube, zones, ptr, rows[1], fs[1])
        self.play(ptr.animate.move_to(P(-2.35, 1.6)), run_time=0.45)
        self.play(FadeIn(rows[0]), FadeIn(fs[0], scale=0.4), run_time=0.35)
        self.until(self.marks['hot'] + 0.1 + DUR['hot'] * 0.62)
        self.play(ptr.animate.move_to(P(-2.35, -1.4)), run_time=0.45)
        self.play(FadeIn(rows[2]), FadeIn(fs[2], scale=0.4), run_time=0.35)
        self.until(self.end - 0.45)
        self.play(ptr.animate.move_to(P(-2.35, 0.1)), run_time=0.4)
        self.until(self.end)
        self.clear_stage(tube, zones, ptr, rows, fs)

    def finish(self):
        m = mascot(1.2).move_to(P(0, -0.6))
        bub = pill(T('我的觀點', 'My take'), ORANGE, 56).move_to(P(0, 2.1))
        bl = VGroup(*[boom(P(x, y), 0.7, c, 12, k) for k, (x, y, c) in enumerate(((-3.1, 1.2, CY), (3.1, 1.2, CG), (-3.0, -1.9, CR), (3.0, -1.9, CB)))])
        self.line('view', m, bub, bl)
        self.play(Rotate(m, 0.2, rate_func=wiggle), run_time=1.4)
        self.until(self.end)
        self.clear_stage(bub, bl)
        fs = VGroup(boom(P(0, 1.6), 1.55, CB, 20, 7))
        q = pill(T('你最喜歡哪一色？', 'Your favorite color?'), PURPLE, 46).move_to(P(0, -2.65))
        d = zh(T('影片為簡化說明・AI 旁白', 'Simplified explanation · AI voice'), 34, WHITE).move_to(P(0, -3.72))
        self.line('end', fs, d)
        self.play(m.animate.scale(0.62).move_to(P(0, -1.05)), fs.animate(rate_func=there_and_back).scale(1.15), run_time=0.8)
        self.play(FadeIn(q, scale=1.3), run_time=0.35)
        sm = VGroup(boom(P(-3.0, -0.9), 1.0, CR, 14, 8), boom(P(3.0, -0.9), 1.0, CY, 14, 9))
        self.play(LaggedStart(*[FadeIn(s, scale=0.2) for s in sm], lag_ratio=0.4), run_time=0.8)
        self.play(Rotate(m, 0.2, rate_func=wiggle), run_time=1.0)
        self.until(self.end)
