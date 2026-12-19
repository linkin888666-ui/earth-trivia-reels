"""Manim 範例：旋轉的硬幣＝量子位元（約 10 秒）
渲染：cd manim_kit && manim -qh demo_qubit.py QubitDemo
（-ql 先看低畫質，-qh 輸出 1080x1920）
"""
from trivia_style import *


def coin(face, color):
    c = VGroup(*sticker(Circle(radius=1.5), color))
    ring = Circle(radius=1.08).set_stroke(WHITE, 8, 0.4)
    return VGroup(c, ring, zh(face, 110, INK).move_to(c))


class QubitDemo(TriviaScene):
    TITLE_ZH = '量子電腦是什麼？'
    TITLE_EN = 'What is a quantum computer?'

    def build(self):
        # 小質登場
        m = mascot(1.0).move_to(STAGE)
        self.play(GrowFromCenter(m), run_time=0.6)
        self.play(Rotate(m.electron, angle=2 * PI, about_point=m[1].get_center()), run_time=1.0)
        self.say('一般位元像躺平的硬幣：不是 0 就是 1', 'A normal bit is a coin lying flat: 0 or 1')
        self.play(m.animate.scale(0.45).move_to([-3.0, -3.0, 0]), run_time=0.6)

        flat = coin('0', GOLD).move_to(STAGE + LEFT * 2.1)
        lab1 = zh('一般位元', 42).next_to(flat, DOWN, buff=0.4)
        self.play(FadeIn(flat, scale=0.5), FadeIn(lab1))
        one = coin('1', GOLD).move_to(flat)
        self.play(Transform(flat, one), run_time=0.5)
        self.wait(0.8)

        self.say('量子位元像旋轉的硬幣：同時是 0 和 1', 'A qubit is a spinning coin: 0 and 1 at once')
        spin = coin('0', '#C9B8FF').move_to(STAGE + RIGHT * 2.1)
        lab2 = zh('量子位元', 42, PURPLE).next_to(spin, DOWN, buff=0.4)
        self.play(FadeIn(spin, scale=0.5), FadeIn(lab2))
        # 用左右壓扁模擬旋轉
        t = ValueTracker(0)
        base = spin.copy()
        def upd(mob):
            import math
            sx = math.cos(t.get_value())
            face = '0' if sx >= 0 else '1'
            new = coin(face, '#C9B8FF').move_to(base)
            new.stretch(max(abs(sx), 0.05), 0)
            mob.become(new)
        spin.add_updater(upd)
        self.play(t.animate.set_value(8 * PI), run_time=4, rate_func=linear)
        spin.clear_updaters()
        self.wait(0.5)
