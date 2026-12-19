"""地球冷知識訓練家：抗量子新鎖是什麼？（約 51 秒，無配音）
渲染：cd episodes/2026-12-20-pqc
      manim -ql pqc.py PQCLock   # 低畫質預覽
      manim -qh pqc.py PQCLock   # 1080x1920 正式輸出
"""
import os, sys, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'manim_kit'))
from trivia_style import *


def padlock(color, scale=1.0):
    shackle = Arc(radius=0.75, start_angle=0, angle=PI).set_stroke(INK, 26)
    shackle_in = Arc(radius=0.75, start_angle=0, angle=PI).set_stroke(GREY, 14)
    legs = VGroup(Line([-0.75, 0, 0], [-0.75, -0.6, 0]), Line([0.75, 0, 0], [0.75, -0.6, 0]))
    legs_ink = legs.copy().set_stroke(INK, 26); legs.set_stroke(GREY, 14)
    top = VGroup(shackle, legs_ink, shackle_in, legs).shift(UP * 0.55)
    body = VGroup(*sticker(RoundedRectangle(corner_radius=0.25, width=2.3, height=1.8), color)).shift(DOWN * 0.6)
    hole = VGroup(Circle(0.18).set_fill(INK, 1).set_stroke(width=0),
                  Rectangle(width=0.12, height=0.4).set_fill(INK, 1).set_stroke(width=0).shift(DOWN * 0.2)).move_to(body).shift(UP * 0.05)
    g = VGroup(top, body, hole)
    g.top = top
    return g.scale(scale)


def qcomputer(scale=1.0):
    tiers = VGroup()
    for i, w in enumerate([2.2, 1.7, 1.2]):
        tiers.add(VGroup(*sticker(RoundedRectangle(corner_radius=0.12, width=w, height=0.32), GOLD, 0.04)).shift(DOWN * i * 0.62))
    rods = VGroup(*[Line([x, 0, 0], [x * 0.6, -1.24, 0]).set_stroke('#C98A1E', 7) for x in (-0.7, 0, 0.7)])
    cap = Line([0, 0.9, 0], [0, 0.16, 0]).set_stroke(INK, 8)
    lab = zh('量子電腦', 34, PURPLE).shift(DOWN * 2.0)
    return VGroup(cap, rods, tiers, lab).scale(scale)


def badge(num, color):
    s = VGroup(*sticker(RoundedRectangle(corner_radius=0.3, width=2.3, height=2.6), color))
    t = VGroup(en('FIPS', 34, WHITE), zh(num, 70, WHITE)).arrange(DOWN, buff=0.1).move_to(s)
    return VGroup(s, t)


class PQCLock(TriviaScene):
    TITLE_ZH = '抗量子新鎖是什麼？'
    TITLE_EN = 'What is a quantum-safe lock?'

    def build(self):
        random.seed(7)
        # 1. 0-5：上次說
        m = mascot(0.9).move_to(STAGE + LEFT * 2.2 + DOWN * 0.3)
        lock = padlock(GREY, 1.3).move_to(STAGE + RIGHT * 1.8)
        self.say('上次說：\n工程師正在換一把新鎖', 'Last time: engineers are building a new lock')
        self.play(GrowFromCenter(m), FadeIn(lock, scale=0.6), run_time=0.7)
        self.play(Rotate(m.electron, 2 * PI, about_point=m[1].get_center()), run_time=1.0)
        self.play(lock.animate.rotate(0.12), run_time=0.25)
        self.play(lock.animate.rotate(-0.24), run_time=0.25)
        self.play(lock.animate.rotate(0.12), run_time=0.25)
        self.wait(1.9)

        # 2. 5-11：單向題
        self.say('現在的鎖：乘起來很簡單，\n拆回去超難', "Today's lock: easy to multiply, super hard to undo")
        self.play(FadeOut(m), lock.animate.scale(0.55).move_to(STAGE + UP * 2.9), run_time=0.5)
        row1 = VGroup(zh('7 × 13', 64), Arrow(LEFT, RIGHT, color=GREEN, stroke_width=12).scale(0.9), zh('91', 64, GREEN)).arrange(RIGHT, buff=0.3)
        fast = zh('一秒算好', 34, GREEN).next_to(row1[1], UP, buff=0.1)
        row2 = VGroup(zh('91', 64), Arrow(LEFT, RIGHT, color=RED, stroke_width=12).scale(0.9), zh('? × ?', 64, RED)).arrange(RIGHT, buff=0.3)
        slow = zh('超大數字要算好久', 34, RED).next_to(row2[1], UP, buff=0.1)
        VGroup(VGroup(fast, row1), VGroup(slow, row2)).arrange(DOWN, buff=0.9).move_to(STAGE + DOWN * 0.5)
        self.play(FadeIn(row1[0]), run_time=0.3)
        self.play(GrowArrow(row1[1]), FadeIn(fast), run_time=0.35)
        self.play(FadeIn(row1[2], scale=1.4), run_time=0.3)
        self.play(FadeIn(row2[0]), run_time=0.3)
        self.play(GrowArrow(row2[1]), FadeIn(slow), run_time=1.8, rate_func=linear)
        self.play(FadeIn(row2[2]), run_time=0.3)
        self.play(Wiggle(row2[2]), run_time=0.8)
        self.wait(0.8)

        # 3. 11-17：量子電腦的捷徑
        self.say('量子電腦剛好找得到\n這種題目的捷徑', 'Quantum computers have a shortcut for this puzzle')
        self.play(FadeOut(VGroup(row1, row2, fast, slow)), lock.animate.scale(1 / 0.55).move_to(STAGE + RIGHT * 1.8), run_time=0.5)
        qc = qcomputer(1.0).move_to(STAGE + LEFT * 2.1 + UP * 0.3)
        self.play(FadeIn(qc, shift=UP * 0.3), run_time=0.5)
        path = ArcBetweenPoints(qc.get_right() + UP * 0.3, lock.get_left() + UP * 0.2, angle=-PI / 3)
        dot = VGroup(*sticker(Star(5, outer_radius=0.35), YELLOW, 0.04))
        self.play(MoveAlongPath(dot, path), run_time=1.0)
        self.play(FadeOut(dot), lock.top.animate.shift(UP * 0.55), lock[1][1].animate.set_fill(RED), run_time=0.5)
        oops = zh('喀！', 60, RED).next_to(lock, UP, buff=0.2)
        self.play(FadeIn(oops, scale=1.6), run_time=0.3)
        self.wait(2.7)

        # 4. 17-25：格子新鎖
        self.say('新鎖換一種題目：\n在超大格子裡找藏起來的點', 'The new lock uses a different puzzle: find a hidden dot in a huge grid')
        self.play(FadeOut(VGroup(qc, lock, oops)), run_time=0.4)
        dots = VGroup()
        for i in range(9):
            for j in range(9):
                p = STAGE + UP * 0.2 + RIGHT * (j - 4) * 0.66 + UP * (i - 4) * 0.64 + RIGHT * (i - 4) * 0.18
                dots.add(Dot(p, radius=0.09, color=PURPLE))
        self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in dots], lag_ratio=0.01), run_time=1.2)
        target = dots[5 * 9 + 6]
        star = VGroup(*sticker(Star(5, outer_radius=0.32), ORANGE, 0.04)).move_to(target)
        new_lock = padlock(GREEN, 0.5).move_to(STAGE + UP * 3.5 + RIGHT * 3.2)
        self.play(FadeIn(star, scale=2), run_time=0.4)
        self.play(Indicate(star, scale_factor=1.4, color=ORANGE), run_time=0.8)
        self.play(star.animate.set_opacity(0), FadeIn(new_lock, scale=0.5), run_time=0.6)
        hint = zh('真的格子有幾百個方向！', 34, PURPLE).move_to(STAGE + UP * 3.6 + LEFT * 0.7)
        self.play(FadeIn(hint), run_time=0.3)
        self.wait(3.6)

        # 5. 25-31：加雜訊
        self.say('再加上雜訊，\n量子電腦也找不到捷徑', 'With noise added, even quantum computers have no shortcut')
        base = [d.get_center() for d in dots]
        offs = [np.array([random.uniform(-0.25, 0.25), random.uniform(-0.25, 0.25), 0]) for _ in dots]
        self.play(*[d.animate.move_to(b + o) for d, b, o in zip(dots, base, offs)], run_time=0.8)
        qc2 = qcomputer(0.5).move_to(STAGE + DOWN * 3.5 + LEFT * 1.0)
        q = VGroup(*[zh('?', 70, RED) for _ in range(3)]).arrange(RIGHT, buff=0.3).next_to(qc2, RIGHT, buff=0.3).shift(UP * 0.4)
        self.play(FadeIn(qc2, shift=UP * 0.3), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(x, scale=1.8) for x in q], lag_ratio=0.3), run_time=0.8)
        offs2 = [np.array([random.uniform(-0.25, 0.25), random.uniform(-0.25, 0.25), 0]) for _ in dots]
        self.play(*[d.animate.move_to(b + o) for d, b, o in zip(dots, base, offs2)], Wiggle(q), run_time=1.2)
        self.play(new_lock.animate.scale(1.25), run_time=0.3)
        self.play(new_lock.animate.scale(0.8), run_time=0.3)
        self.wait(2.1)

        # 6. 31-38：NIST 三套標準
        self.say('2024年，美國已經公布\n三套新鎖標準', 'In 2024, the U.S. published three new lock standards')
        self.play(FadeOut(VGroup(dots, star, qc2, q, hint, new_lock)), run_time=0.4)
        badges = VGroup(badge('203', BLUE), badge('204', PURPLE), badge('205', GREEN)).arrange(RIGHT, buff=0.35).move_to(STAGE + UP * 0.3)
        year = zh('2024 年 8 月', 54, INK).next_to(badges, UP, buff=0.6)
        self.play(FadeIn(year, shift=DOWN * 0.2), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(b, scale=0.4) for b in badges], lag_ratio=0.35), run_time=1.2)
        note = zh('美國國家標準與技術研究院 NIST', 32, '#6E6880').next_to(badges, DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.3)
        self.wait(4.5)

        # 7. 38-45：比特幣 BIP-360
        self.say('比特幣也有換鎖提案，\n現在還在討論中', 'Bitcoin has a lock-swap plan too, still being discussed')
        self.play(FadeOut(VGroup(badges, year, note)), run_time=0.4)
        coin = VGroup(*sticker(Circle(radius=1.4), GOLD), Circle(radius=1.05).set_stroke(WHITE, 8, 0.5), en('BTC', 64, INK))
        coin.move_to(STAGE + LEFT * 1.9)
        paper = VGroup(*sticker(Rectangle(width=2.6, height=3.2), WHITE, 0.03))
        ptxt = VGroup(en('BIP-360', 44, PURPLE), zh('草案', 48, INK),
                      *[Line(LEFT * 0.9, RIGHT * 0.9).set_stroke(GREY, 8) for _ in range(3)]).arrange(DOWN, buff=0.22)
        doc = VGroup(paper, ptxt.move_to(paper)).move_to(STAGE + RIGHT * 2.0)
        self.play(FadeIn(coin, scale=0.5), run_time=0.5)
        self.play(FadeIn(doc, shift=LEFT * 0.4), run_time=0.5)
        m2 = mascot(0.55, 'wow').next_to(doc, DOWN, buff=0.5)
        self.play(GrowFromCenter(m2), run_time=0.4)
        self.play(Rotate(coin, 2 * PI, axis=UP), run_time=1.2)
        self.wait(3.8)

        # 8. 45-51：今日單字＋簡化說明
        self.say('今日單字：抗量子\nquantum-safe', 'Word of the day: quantum-safe')
        self.play(FadeOut(VGroup(coin, doc, m2)), run_time=0.4)
        card = VGroup(*sticker(RoundedRectangle(corner_radius=0.4, width=7.6, height=3.2), PURPLE))
        w = VGroup(en('quantum-safe', 76, YELLOW), zh('抗量子', 70, WHITE)).arrange(DOWN, buff=0.25).move_to(card)
        wc = VGroup(card, w).move_to(STAGE + UP * 0.9)
        m3 = mascot(0.6).next_to(wc, DOWN, buff=0.35).shift(LEFT * 2.3)
        disc = zh('影片為簡化說明', 40, '#6E6880').next_to(wc, DOWN, buff=0.6).shift(RIGHT * 1.1)
        self.play(FadeIn(wc, scale=0.6), run_time=0.5)
        self.play(GrowFromCenter(m3), FadeIn(disc), run_time=0.5)
        self.play(Rotate(m3.electron, 2 * PI, about_point=m3[1].get_center()), run_time=1.0)
        self.wait(3.0)
