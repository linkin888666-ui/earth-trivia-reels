# 地球冷知識訓練家 Earth Trivia Trainer

YouTube 頻道「皇后炸彈」（@somedaystopcry）的科普 Shorts 動畫程式。

## 頻道規則
- 9:16 直式，約 45–55 秒，10 歲也聽得懂
- 小質貼紙風（原創吉祥物：橘色圓粒子＋紫色軌道環）
- 大標題、中英雙字幕、原創背景音樂，**不配音**
- 片尾與說明欄都加「影片為簡化說明」，說明欄附來源
- 不畫真人漫畫像、不用任何既有卡通角色、不放新聞照片
- 由 Buffer 排程發到 YouTube（每 24 小時限一則）

## 用法
```bash
pip install --break-system-packages cairocffi soundfile numpy
python3 music.py 51                       # 產生 music.wav（秒數）
cd episodes/2026-12-19-quantum
python3 qc.py still 2.5 20 45             # 先看幾張畫格
python3 qc.py video                       # 輸出 qc_silent.mp4
ffmpeg -i qc_silent.mp4 -i ../../music.wav -map 0:v -map 1:a -c:v copy -c:a aac -shortest out.mp4
```

## Manim 套件（manim_kit/）
需要較精緻的科學圖解時改用 [Manim Community](https://github.com/ManimCommunity/manim)。
`trivia_style.py` 已設定好 9:16 畫面、小質、紫色標題、中英字幕（只用 Text，不需要 LaTeX）。

```bash
apt-get install -y libpango1.0-dev pkg-config   # Linux 首次安裝
pip install --break-system-packages manim
cd manim_kit
manim -ql demo_qubit.py QubitDemo   # 低畫質快速預覽
manim -qh demo_qubit.py QubitDemo   # 1080x1920 正式輸出
```

新集數寫法：繼承 `TriviaScene`，設定 `TITLE_ZH`／`TITLE_EN`，在 `build()` 裡畫圖，用 `self.say(中文, English)` 換字幕。
想要第 1 格就有完整畫面（建議），改繼承 `EpisodeScene`，用 `say(中文, English, 圖)`、`clear_stage()`、`until(秒)` 排時間，範例見 episodes/2026-12-26-goosebumps。

## 集數
| 日期 | 主題 | 資料夾 |
|---|---|---|
| 2026-12-19 | 量子電腦是什麼？ | episodes/2026-12-19-quantum |
| 2026-12-20 | 抗量子新鎖是什麼？（manim） | episodes/2026-12-20-pqc |
| 2026-12-21 | 冬至為什麼白天最短？（manim，配樂用 `music.py 52.5 winter`） | episodes/2026-12-21-solstice |
| 2026-12-22 | 世界上最冷可以多冷？（manim，配樂用 `music.py 52.5 ice`） | episodes/2026-12-22-absolute-zero |
| 2026-12-23 | 今年最大的月亮為什麼變大？（manim，慢板配樂用 `music.py 52.5 moon`） | episodes/2026-12-23-supermoon |
| 2026-12-24 | 為什麼不能比光快？（manim，配樂用 `music.py 52.5 light`） | episodes/2026-12-24-light-speed |
| 2026-12-25 | 寒流是從哪裡來的？（manim，慢板配樂用 `music.py 52.5 cold`） | episodes/2026-12-25-cold-surge |
| 2026-12-26 | 為什麼會起雞皮疙瘩？（manim，慢板配樂用 `music.py 52.5 moon`） | episodes/2026-12-26-goosebumps |
| 2026-12-28 | 摸門把為什麼會被電？（manim，慢板配樂用 `music.py 52.5 cold`） | episodes/2026-12-28-static-shock |
| 2026-12-30 | 全世界誰最先跨年？（manim，慢板配樂用 `music.py 52.5 moon`；世界地圖 `world.json`） | episodes/2026-12-30-first-new-year |
| 2027-01-02 | 泡水手指為什麼會皺？（manim，實驗結構，慢板配樂用 `music.py 55 cold`；`VLANG=en` 為英文 AI 旁白版，見 `voice.py`） | episodes/2027-01-02-wrinkly-fingers |
