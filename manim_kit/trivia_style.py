"""地球冷知識訓練家：Manim 頻道風格套件
- 9:16 直式 1080x1920、30fps
- 小質吉祥物、紫色大標題、中英雙字幕、貼紙白框
只用 Text（不需要 LaTeX），中文字型用 Noto Sans CJK TC。

用法：
    from trivia_style import *
    class MyScene(TriviaScene):
        TITLE_ZH = '量子電腦是什麼？'
        TITLE_EN = 'What is a quantum computer?'
        def build(self):
            self.say('中文字幕', 'English subtitle', hold=3)
"""
from manim import *

# ---------- 9:16 畫面設定 ----------
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_rate = 30
config.frame_height = 16.0
config.frame_width = 9.0
config.background_color = '#FFF4D6'

FONT = 'Noto Sans CJK TC'
INK, ORANGE, PINK, BLUE = '#2B2140', '#FF8A3D', '#FF6FA5', '#3DA5FF'
GREEN, YELLOW, PURPLE, RED = '#34C27A', '#FFD23D', '#8B6CFF', '#FF4D5E'
GOLD, GREY, ICE = '#F2B544', '#B9B4C7', '#BFEFFF'

TITLE_Y = 6.3      # 標題中心
SUB_Y = -5.6       # 字幕中心
STAGE = ORIGIN + UP * 0.6   # 圖解區中心


def sticker(mob, fill, outline=0.09):
    """貼紙效果：白色粗外框 + 深色細框 + 填色。回傳 VGroup(白框, 本體)。"""
    body = mob.copy().set_fill(fill, 1).set_stroke(INK, 5)
    back = mob.copy().set_fill(WHITE, 1).set_stroke(WHITE, 5 + outline * 300)
    return VGroup(back, body)


def zh(s, size=60, color=INK, weight=BOLD):
    return Text(s, font=FONT, font_size=size, color=color, weight=weight)


def en(s, size=36, color=YELLOW):
    return Text(s, font=FONT, font_size=size, color=color, weight=BOLD)


def fit(mob, maxw):
    """太寬就縮小到 maxw 以內。"""
    if mob.width > maxw:
        mob.scale_to_fit_width(maxw)
    return mob


def wrap_lines(s, maxlen):
    """中文每行最多 maxlen 字；英文以單字換行；字串裡的 \\n 會強制換行。"""
    if '\n' in s:
        return [l for part in s.split('\n') for l in wrap_lines(part, maxlen)]
    if all(ord(c) < 0x2000 for c in s):
        words, lines, cur = s.split(), [], ''
        for w in words:
            if len(cur) + len(w) + 1 > maxlen and cur:
                lines.append(cur); cur = w
            else:
                cur = (cur + ' ' + w).strip()
        return lines + [cur]
    return [s[i:i + maxlen] for i in range(0, len(s), maxlen)]


def title_card(zh_s, en_s):
    box = RoundedRectangle(corner_radius=0.45, width=8.4, height=2.2)
    t1 = zh(zh_s, 80, WHITE)
    t2 = en(en_s, 36, YELLOW)
    txt = fit(VGroup(t1, t2).arrange(DOWN, buff=0.15), 7.6)
    return VGroup(*sticker(box, PURPLE), txt).move_to(UP * TITLE_Y)


def subtitle_card(zh_s, en_s):
    zl = VGroup(*[fit(zh(l, 48, WHITE), 7.8) for l in wrap_lines(zh_s, 13)]).arrange(DOWN, buff=0.12)
    el = VGroup(*[fit(en(l, 30, YELLOW), 7.8) for l in wrap_lines(en_s, 46)]).arrange(DOWN, buff=0.06)
    txt = VGroup(zl, el).arrange(DOWN, buff=0.2)
    box = RoundedRectangle(corner_radius=0.35, width=8.4, height=txt.height + 0.6)
    box.set_fill(INK, 0.9).set_stroke(width=0)
    g = VGroup(box, txt.move_to(box))
    return g.move_to(UP * SUB_Y)


def mascot(scale=1.0, mood='happy'):
    """小質：橘色圓粒子＋紫色軌道環＋藍色小電子。"""
    body = sticker(Circle(radius=1.1), ORANGE)
    orbit = Ellipse(width=3.0, height=0.96).rotate(-0.35).set_stroke(PURPLE, 10)
    eyes = VGroup()
    for x in (-0.38, 0.38):
        eyes.add(Circle(0.22).set_fill(WHITE, 1).set_stroke(width=0).move_to([x, 0.15, 0]))
        eyes.add(Circle(0.12).set_fill(INK, 1).set_stroke(width=0).move_to([x + 0.05, 0.12, 0]))
        eyes.add(Circle(0.04).set_fill(WHITE, 1).set_stroke(width=0).move_to([x + 0.09, 0.17, 0]))
    cheeks = VGroup(*[Circle(0.18).set_fill(PINK, 0.55).set_stroke(width=0).move_to([x, -0.3, 0])
                      for x in (-0.6, 0.6)])
    if mood == 'wow':
        mouth = Circle(0.16).set_fill(INK, 1).set_stroke(width=0).move_to([0, -0.4, 0])
    else:
        mouth = Arc(radius=0.26, start_angle=PI + 0.2, angle=PI - 0.4).set_stroke(INK, 7).move_to([0, -0.32, 0])
    electron = VGroup(*sticker(Circle(0.16), BLUE, 0.04)).move_to(orbit.point_from_proportion(0.1))
    g = VGroup(orbit, body, cheeks, eyes, mouth, electron)
    g.electron, g.orbit = electron, orbit
    return g.scale(scale)


class TriviaScene(Scene):
    """所有集數的基底：自動放標題、頻道名，提供 say() 換字幕。"""
    TITLE_ZH = '標題'
    TITLE_EN = 'Title'

    def construct(self):
        self.sub = None
        self.add(Rectangle(width=9, height=16).set_fill(color=['#D9F0FF', '#FFF4D6'], opacity=1)
                 .set_stroke(width=0).set_sheen_direction(UP))
        self.title = title_card(self.TITLE_ZH, self.TITLE_EN)
        self.play(GrowFromCenter(self.title), run_time=0.5)
        self.add(zh('地球冷知識訓練家', 30, '#6E6880').to_edge(DOWN, buff=0.2))
        self.build()

    def say(self, zh_s, en_s, hold=0.0):
        new = subtitle_card(zh_s, en_s)
        if self.sub is None:
            self.play(FadeIn(new, scale=0.9), run_time=0.35)
        else:
            self.play(FadeOut(self.sub, run_time=0.2), FadeIn(new, scale=0.9), run_time=0.35)
        self.sub = new
        if hold:
            self.wait(hold)

    def build(self):
        pass
