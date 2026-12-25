"""地球冷知識訓練家：為什麼會起雞皮疙瘩？（約 52 秒，無配音）
渲染：cd episodes/2026-12-26-goosebumps
      manim -qh goosebumps.py Goosebumps   # 1080x1920 正式輸出
配樂：python3 ../../music.py 52.5 moon
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'manim_kit'))
from trivia_style import *

SKIN, DERMIS, HAIR = '#FFD9BD', '#FFC2A1', '#5A3B2E'
MUSCLE, FUR, FUR_IN, AIR = '#E8455A', '#C98A4B', '#F0C48A', '#FFB347'
SOFT = '#6E6880'
SY = STAGE[1]


def skin_row(t, xs, y0, hair=1.5, w=9.0, depth=2.0, bump=0.42, lean=1.05, width=9, alpha=1.0):
    """皮膚側面：t=0 毛躺著、皮膚平；t=1 毛站直、皮膚鼓起。"""
    X = np.linspace(-w / 2, w / 2, 260)
    Y = y0 + sum(bump * t * np.exp(-((X - x) / 0.3) ** 2) for x in xs)
    top = [np.array([a, b, 0]) for a, b in zip(X, Y)]
    body = Polygon(*top, [w / 2, y0 - depth, 0], [-w / 2, y0 - depth, 0]).set_fill(SKIN, 1).set_stroke(width=0)
    edge = VMobject().set_points_as_corners(top).set_stroke(INK, 7)
    hs, th = VGroup(), lean * (1 - t) + 0.04
    for x in xs:
        p = np.array([x, y0 + bump * t, 0])
        q = p + hair * np.array([np.sin(th), np.cos(th), 0])
        c = p + hair * 0.55 * np.array([np.sin(th * 0.7), np.cos(th * 0.7), 0])
        hs.add(VMobject().set_points_smoothly([p + DOWN * 0.05, c, q]).set_stroke(HAIR, width))
    return VGroup(hs, body, edge)


def follicle(t, o):
    """放大的一根毛：毛囊、小肌肉（豎毛肌）、皮膚。o 是毛孔位置（皮膚平的時候）。"""
    bump, th = 0.55 * t, 0.75 * (1 - t) + 0.06
    X = np.linspace(-4.5, 4.5, 200) - o[0]
    f = lambda x: bump * np.exp(-(x / 0.75) ** 2)
    top = [o + np.array([x, f(x), 0]) for x in X]
    low = 3.3
    der = Polygon(*top, [4.5, o[1] - low, 0], [-4.5, o[1] - low, 0]).set_fill(DERMIS, 1).set_stroke(width=0)
    epi = Polygon(*top, *[p + DOWN * 0.4 for p in reversed(top)]).set_fill(SKIN, 1).set_stroke(width=0)
    edge = VMobject().set_points_as_corners(top).set_stroke(INK, 7)
    d = np.array([np.sin(th), np.cos(th), 0])
    e = o + UP * bump
    bulb = e - d * 2.45
    sheath = Line(e - d * 0.05, bulb).set_stroke('#F7A583', 44)
    tip = Circle(0.34).set_fill('#F7A583', 1).set_stroke(INK, 4).move_to(bulb)
    hair = VMobject().set_points_smoothly([bulb, e, e + d * 1.3 + RIGHT * 0.1 * (1 - t), e + d * 2.5 + RIGHT * 0.35 * (1 - t)]).set_stroke(HAIR, 17)
    a, b = e - d * 1.8 + RIGHT * 0.2, o + np.array([2.35 - 0.55 * t, -0.42, 0])
    n = rotate_vector(normalize(b - a), PI / 2)
    fat = 0.15 + 0.15 * t                     # 拉緊時變短變粗
    mus = VMobject().set_points_smoothly([a, (a + b) / 2 + n * fat, b, (a + b) / 2 - n * fat, a]).set_fill(MUSCLE, 1).set_stroke(INK, 5)
    g = VGroup(der, epi, edge, sheath, mus, tip, hair)
    g.mus = mus
    return g


def critter(f, c, r=1.15, col=FUR, inner=FUR_IN, ears='tri', mood='ok', n=46):
    """毛茸茸的原創小動物：f 是毛豎起來的長度。"""
    pts = []
    for i in range(2 * n):
        a = TAU * i / (2 * n)
        rr = r + (f if i % 2 == 0 else f * 0.35)
        pts.append(c + rr * np.array([np.cos(a), 0.94 * np.sin(a), 0]))
    E = VGroup()
    for s in (-1, 1):
        if ears == 'tri':
            E.add(Polygon(*[c + np.array([s * x, y, 0]) * r for x, y in [(0.35, 0.8), (0.95, 0.55), (0.86, 1.45)]]).set_fill(col, 1).set_stroke(INK, 5))
        else:
            E.add(Circle(0.5 * r).set_fill(col, 1).set_stroke(INK, 5).move_to(c + np.array([s * 0.78, 0.85, 0]) * r),
                  Circle(0.28 * r).set_fill(PINK, 0.7).set_stroke(width=0).move_to(c + np.array([s * 0.78, 0.85, 0]) * r))
    body = Polygon(*pts).set_fill(col, 1).set_stroke(INK, 5)
    face = VGroup(Ellipse(width=1.5 * r, height=1.25 * r).set_fill(inner, 1).set_stroke(width=0).move_to(c + DOWN * 0.1 * r))
    for x in (-0.33, 0.33):
        face.add(Circle(0.17 * r).set_fill(WHITE, 1).set_stroke(INK, 3).move_to(c + np.array([x, 0.12, 0]) * r),
                 Circle(0.095 * r).set_fill(INK, 1).set_stroke(width=0).move_to(c + np.array([x, 0.12, 0]) * r),
                 Circle(0.13 * r).set_fill(PINK, 0.55).set_stroke(width=0).move_to(c + np.array([x * 1.65, -0.2, 0]) * r))
    face.add(Triangle().scale(0.08 * r).rotate(PI).set_fill(INK, 1).set_stroke(width=0).move_to(c + DOWN * 0.12 * r))
    if mood == 'ok':
        face.add(Arc(radius=0.17 * r, start_angle=PI + 0.3, angle=PI - 0.6).set_stroke(INK, 5).move_to(c + DOWN * 0.34 * r))
    else:
        face.add(Polygon(*[c + np.array(p) * r for p in [(-0.25, -0.28, 0), (0.25, -0.28, 0), (0, -0.55, 0)]]).set_fill(INK, 1).set_stroke(width=0),
                 *[Line(c + np.array([k * 0.6, 0.5, 0]) * r, c + np.array([k * 0.16, 0.3, 0]) * r).set_stroke(INK, 8) for k in (-1, 1)])
    return VGroup(E, body, face)


def monster(c, r=1.0):
    """想來抓小動物的紫色怪獸（原創）。"""
    b = VGroup(*sticker(RoundedRectangle(corner_radius=0.7 * r, width=2.0 * r, height=2.2 * r), PURPLE, 0.03))
    g = VGroup(b)
    for x in (-0.4, 0.4):
        g.add(Circle(0.26 * r).set_fill(WHITE, 1).set_stroke(INK, 4).move_to(np.array([x, 0.35, 0]) * r),
              Circle(0.12 * r).set_fill(INK, 1).set_stroke(width=0).move_to(np.array([x - 0.08, 0.35, 0]) * r))
    g.add(Ellipse(width=0.5 * r, height=0.6 * r).set_fill(INK, 1).set_stroke(width=0).move_to(DOWN * 0.4 * r))
    return g.move_to(c)


def flake(p, r=0.25):
    return VGroup(*[Line(p - r * np.array([np.cos(a), np.sin(a), 0]), p + r * np.array([np.cos(a), np.sin(a), 0])) for a in (0, PI / 3, TAU / 3)]).set_stroke(BLUE, 7)


def note(p, s=1.0, col=PURPLE):
    return VGroup(Ellipse(width=0.42, height=0.32).rotate(0.35).set_fill(col, 1).set_stroke(INK, 3), Line([0.18, 0.05, 0], [0.18, 0.95, 0]).set_stroke(INK, 7),
                  Line([0.18, 0.95, 0], [0.55, 0.7, 0]).set_stroke(INK, 9)).scale(s).move_to(p)


class Goosebumps(EpisodeScene):
    TITLE_ZH = '為什麼會起雞皮疙瘩？'
    TITLE_EN = 'Why do we get goosebumps?'
    SKY = ('#CDE8FF', '#FFF6E6')
    SPECKLE = 26

    def build(self):
        self.s1_hook()
        self.s2_muscle()
        self.s3_fur()
        self.s4_big()
        self.s5_same()
        self.s6_short()
        self.s7_mouse()
        self.s8_word()

    # 1. 0-5.5 鉤子
    def s1_hook(self):
        t = ValueTracker(0)
        xs = [-3.4, -1.7, 0, 1.7, 3.4]
        sk = always_redraw(lambda: skin_row(t.get_value(), xs, SY - 0.9, 1.6, depth=2.6))
        face = VGroup()
        for x in (-0.55, 0.55):
            face.add(Circle(0.3).set_fill(WHITE, 1).set_stroke(INK, 4).move_to([x, SY - 2.1, 0]), Circle(0.15).set_fill(INK, 1).set_stroke(width=0).move_to([x, SY - 2.1, 0]),
                     Circle(0.24).set_fill(PINK, 0.6).set_stroke(width=0).move_to([x * 2.1, SY - 2.55, 0]))
        face.add(VMobject().set_points_as_corners([[-0.45 + 0.15 * i, SY - 2.85 + 0.1 * (i % 2), 0] for i in range(7)]).set_stroke(INK, 7))
        fl = VGroup(*[flake(np.array([x, SY + y, 0])) for x, y in [(-3.3, 3.3), (-1.2, 2.6), (1.2, 2.3), (3.4, 3.2)]])
        self.say('雞皮疙瘩，是你的身體\n想把「毛」豎起來！', 'Your body is trying to puff up its fur!', sk, face, fl)
        self.play(t.animate.set_value(1), fl.animate.shift(DOWN * 0.7), run_time=1.0, rate_func=rate_functions.ease_out_back)
        tag = pill('毛站起來了！', RED, 52).move_to([0, SY + 3.4, 0])
        self.play(FadeIn(tag, scale=1.4), run_time=0.3)
        self.play(self.shiver(face, 1.4), run_time=1.4)
        self.play(t.animate.set_value(0.25), run_time=0.5)
        self.play(t.animate.set_value(1), run_time=0.4, rate_func=rate_functions.ease_out_back)
        self.until(5.5)
        self.clear_stage(sk, face, fl, tag)

    # 2. 5.5-13.5 小肌肉
    def s2_muscle(self):
        t = ValueTracker(0)
        o = np.array([-0.5, SY - 0.1, 0])
        fo = always_redraw(lambda: follicle(t.get_value(), o))
        self.say('毛的底下，\n有一條超級小的肌肉！', 'Under each hair sits a tiny muscle', fo)
        lb = pill('豎毛肌', MUSCLE, 46).move_to([2.75, SY - 2.55, 0])
        ln = Line([2.4, SY - 2.1, 0], [1.0, SY - 1.1, 0]).set_stroke(INK, 6)
        self.play(Create(ln), FadeIn(lb, scale=1.3), run_time=0.45)
        h = zh('毛', 52, HAIR).move_to([2.6, SY + 2.1, 0])
        self.play(FadeIn(h), run_time=0.3)
        self.play(Indicate(lb, color=None, scale_factor=1.12), run_time=0.9)
        self.until(9.3)
        self.say('一冷它就拉緊，毛站直，\n皮膚也鼓起一顆！', 'Cold makes it pull: hair up, bump up!')
        fl = VGroup(flake(np.array([-3.5, SY + 2.9, 0])), flake(np.array([-2.4, SY + 1.8, 0])), flake(np.array([3.6, SY + 3.2, 0])))
        self.play(FadeIn(fl, shift=DOWN * 0.4), run_time=0.3)
        self.play(t.animate.set_value(1), h.animate.move_to([0.45, SY + 2.6, 0]), ln.animate.put_start_and_end_on([2.4, SY - 2.1, 0], [0.75, SY - 0.95, 0]), run_time=0.9, rate_func=rate_functions.ease_in_out_sine)
        b = pill('雞皮疙瘩', ORANGE, 46).move_to([-2.45, SY + 0.85, 0])
        self.play(FadeIn(b, scale=1.4), run_time=0.35)
        self.until(13.5)
        self.clear_stage(fo, lb, ln, h, fl, b)

    # 3. 13.5-20.5 羽絨衣
    def s3_fur(self):
        f = ValueTracker(0.12)
        c = np.array([0, SY + 0.1, 0])
        cr = always_redraw(lambda: critter(f.get_value(), c, 1.5))
        self.say('毛茸茸的動物靠這招，\n把暖空氣留在毛裡！', 'Fluffed-up fur traps warm air', cr)
        air = always_redraw(lambda: Annulus(inner_radius=1.45, outer_radius=1.5 + f.get_value() * 1.12 + 0.18).stretch(0.95, 1).set_fill(AIR, 0.5 * min(1, f.get_value() / 0.6)).set_stroke(width=0).move_to(c))
        self.add(air); self.bring_to_front(cr)
        fl = VGroup(*[flake(np.array([x, SY + y, 0]), 0.28) for x, y in [(-3.6, 2.9), (3.5, 3.1), (-3.7, -0.6), (3.7, -0.9)]])
        self.play(FadeIn(fl), run_time=0.3)
        self.play(f.animate.set_value(0.95), run_time=1.0, rate_func=rate_functions.ease_out_back)
        lb = pill('暖空氣層', ORANGE, 46).move_to([-2.5, SY + 2.75, 0])
        self.play(FadeIn(lb, scale=1.3), run_time=0.3)
        for v in (0.8, 0.95):
            self.play(f.animate.set_value(v), run_time=0.45)
        p = pill('就像穿上羽絨衣！', PURPLE, 50).move_to([0, SY - 3.3, 0])
        self.play(FadeIn(p, scale=1.3), run_time=0.35)
        self.play(*[Rotate(k, PI / 3) for k in fl], run_time=1.2)
        self.until(20.5)
        self.clear_stage(cr, air, fl, lb, p)

    # 4. 20.5-26.5 變大隻
    def s4_big(self):
        f, r = ValueTracker(0.1), ValueTracker(0.95)
        gy = SY - 2.2
        gr = Line([-4.5, gy, 0], [4.5, gy, 0]).set_stroke(INK, 7)
        cr = always_redraw(lambda: critter(f.get_value(), np.array([-2.0, gy + r.get_value() + f.get_value() * 0.9, 0]), r.get_value(), mood='ok' if f.get_value() < 0.4 else 'grr'))
        mo = monster([2.9, gy + 1.35, 0], 1.2)
        self.say('還能讓自己變大隻，\n把敵人嚇跑！', 'It also makes them look big and scary', gr, cr, mo)
        self.play(mo.animate.shift(LEFT * 0.7), run_time=0.6)
        w = pill('變大！', RED, 60).move_to([-2.0, SY + 3.2, 0])
        self.play(f.animate.set_value(0.95), r.animate.set_value(1.15), FadeIn(w, scale=1.6), run_time=0.45, rate_func=rate_functions.ease_out_back)
        self.play(self.shiver(mo, 0.8), run_time=0.8)
        ex = zh('快跑！', 56, PURPLE).move_to([2.7, SY + 1.9, 0])
        self.play(FadeIn(ex), run_time=0.2)
        self.play(mo.animate.shift(RIGHT * 1.45), run_time=0.7, rate_func=rate_functions.ease_in_sine)
        self.until(26.5)
        self.clear_stage(gr, cr, mo, w, ex)

    # 5. 26.5-33.5 毛囊密度
    def s5_same(self):
        self.say('你知道嗎？人和黑猩猩，\n毛囊密度差不多！', 'Humans and chimps: similar follicle density!')
        L = VGroup()
        for cx, name, col, hl, hw, hc in [(-2.15, '人', '#FFD9BD', 0.2, 3, '#B98A6E'), (2.15, '黑猩猩', '#8A6A5C', 0.72, 12, '#2B1D1A')]:
            bg = card(4.0, 4.2, col, 0.35).move_to([cx, SY + 1.35, 0])
            dots, hairs = VGroup(), VGroup()
            for i in range(4):
                for j in range(4):
                    p = np.array([cx - 1.35 + 0.8 * i + 0.12 * (j % 2), SY + 2.85 - 0.88 * j, 0])
                    dots.add(Circle(0.1).set_fill(RED, 1).set_stroke(WHITE, 3).move_to(p))
                    hairs.add(Line(p, p + hl * np.array([0.45, -0.89, 0])).set_stroke(hc, hw))
            nm = zh(name, 52, INK).move_to([cx, SY - 1.25, 0])
            self.play(FadeIn(bg), FadeIn(nm), run_time=0.25)
            self.play(LaggedStart(*[FadeIn(d, scale=2) for d in dots], lag_ratio=0.08), run_time=0.7)
            L.add(VGroup(bg, dots, hairs, nm))
        p = pill('毛囊差不多密！', RED, 54).move_to([0, SY - 2.5, 0])
        self.play(FadeIn(p, scale=1.4), run_time=0.35)
        k = zh('紅點＝毛囊，就是長毛的地方', 40, INK).move_to([0, SY - 3.5, 0])
        self.play(FadeIn(k), run_time=0.3)
        self.wait(0.9)
        self.play(*[Create(h) for g in L for h in g[2]], run_time=0.8)
        n = zh('差別在：人的毛又細又短', 42, INK).move_to([0, SY - 3.5, 0])
        self.play(FadeOut(k), FadeIn(n), run_time=0.3)
        self.until(33.5)
        self.clear_stage(L, p, n)

    # 6. 33.5-40 人的毛太短
    def s6_short(self):
        t = ValueTracker(0)
        y0, xs = SY - 0.9, [-3.6, -2.4, -1.2, 0, 1.2, 2.4, 3.6]
        sk = always_redraw(lambda: skin_row(t.get_value(), xs, y0, 0.45, depth=1.7, bump=0.35, width=5))
        self.say('所以就算毛全站起來，\n也留不住暖空氣！', "Our hair is too short to hold warm air", sk)
        self.play(t.animate.set_value(1), run_time=0.7, rate_func=rate_functions.ease_out_back)
        hs = VGroup(*[heat(np.array([x, y0 + 0.75, 0]), 1.0) for x in (-3.0, -1.8, -0.6, 0.6, 1.8, 3.0)])
        self.play(LaggedStart(*[FadeIn(h, shift=UP * 0.3) for h in hs], lag_ratio=0.15), run_time=0.7)
        lb = zh('熱氣跑掉了～', 48, RED).move_to([0, SY + 2.9, 0])
        self.play(hs.animate.shift(UP * 0.7), FadeIn(lb), run_time=1.3, rate_func=linear)
        coat = pill('還是乖乖穿外套吧！', BLUE, 54).move_to([0, SY - 3.4, 0])
        self.play(FadeIn(coat, scale=1.3), hs.animate.shift(UP * 0.1), run_time=0.4)
        self.until(40)
        self.clear_stage(sk, hs, lb, coat)

    # 7. 40-46.5 老鼠實驗
    def s7_mouse(self):
        f = ValueTracker(0.08)
        c = np.array([0, SY + 0.35, 0])
        ms = always_redraw(lambda: critter(f.get_value(), c, 1.4, '#B9B4C7', '#E9E6F2', ears='round'))
        tail = VMobject().set_points_smoothly([c + np.array(p) for p in [(1.2, -0.7, 0), (2.2, -1.2, 0), (2.7, -0.5, 0), (3.4, -0.8, 0)]]).set_stroke(PINK, 14)
        self.say('科學家用老鼠發現：\n冷久了，還會長新毛！', 'In mice, lasting cold even grows new hair', tail, ms)
        fl = VGroup(*[flake(np.array([x, SY + y, 0]), 0.28) for x, y in [(-3.5, 3.0), (3.5, 2.8), (-3.6, 0.3)]])
        self.play(FadeIn(fl), self.shiver(tail, 0.8), run_time=0.8)
        d = pill('不到 2 週', RED, 56).move_to([0, SY - 2.35, 0])
        self.play(f.animate.set_value(0.8), FadeIn(d, scale=1.3), run_time=1.6)
        n = zh('2020 年的老鼠實驗，人類還不確定', 36, SOFT).move_to([0, SY - 3.45, 0])
        self.play(FadeIn(n), run_time=0.3)
        self.until(46.5)
        self.clear_stage(ms, tail, fl, d, n)

    # 8. 46.5-52.5 單字卡
    def s8_word(self):
        bx = card(7.8, 3.6, PURPLE, 0.4)
        w = VGroup(zh('今日單字', 36, WHITE), en('goosebumps', 78, YELLOW), zh('雞皮疙瘩', 52, WHITE)).arrange(DOWN, buff=0.25).move_to(bx)
        wc = VGroup(bx, w).move_to(STAGE + UP * 1.3)
        self.say('聽到很感動的歌，\n你也會起雞皮疙瘩嗎？', 'Does music give you goosebumps too?', wc)
        m = mascot(0.65).move_to([0, SY - 1.75, 0])
        ns = VGroup(note(np.array([-2.7, SY - 1.8, 0]), 1.1, PINK), note(np.array([2.6, SY - 1.5, 0]), 1.1, BLUE), note(np.array([-1.7, SY - 1.2, 0]), 0.7, YELLOW))
        disc = zh('影片為簡化說明', 40, INK).move_to([0, SY - 3.35, 0])
        self.play(GrowFromCenter(m), FadeIn(ns), FadeIn(disc), run_time=0.45)
        self.play(Rotate(m.electron, TAU, about_point=m[1].get_center()), ns.animate.shift(UP * 0.25), run_time=1.6, rate_func=there_and_back_with_pause)
        self.play(Rotate(m, 0.2, rate_func=wiggle), run_time=1.4)
        self.until(52.5)
