# 使用者 2027-01-02 的原話：「抓的更牢，那个是身体演化而来的。」（只修錯字、補「我覺得」）
VIEW_ZH = '我覺得是為了抓得更牢，\n那是身體演化而來的。'
VIEW_EN = "I think it's for better grip: we evolved it."

# 英文旁白：(id, 影片開始秒數, 旁白, 英文字幕)。秒數要和 wrinkly_fingers.py 的 until() 一致，順序要和 say() 一致。
TOTAL = 55.0
LINES = [
    ('hook', 0.0, "Wrinkled fingers aren't just soggy skin. Your nerves give the order!", "Wrinkled fingers aren't\njust soggy skin.\nYour nerves give the order!"),
    ('soak', 5.5, 'Soak one finger in warm water for thirty minutes.', 'Soak one finger in warm\nwater for 30 minutes.'),
    ('swell', 9.2, 'Only the wet one wrinkles. Is it swelling?', 'Only the wet one wrinkles.\nIs it swelling?'),
    ('clue', 12.5, 'But doctors noticed: fingers with nerve damage may not wrinkle at all!', 'But doctors noticed: fingers\nwith nerve damage may\nnot wrinkle at all!'),
    ('vessel', 18.5, 'Your nerves tell the blood vessels under the skin to shrink.', 'Your nerves tell the blood vessels\nunder the skin to shrink.'),
    ('fold', 22.7, "There's less volume inside, so the skin folds into wrinkles.", "There's less volume inside,\nso the skin folds into wrinkles."),
    ('marble', 27.5, 'Do wrinkles help? In one test, wrinkled fingers moved wet marbles twelve percent faster!', 'Do wrinkles help? In one test,\nwrinkled fingers moved\nwet marbles 12% faster!'),
    ('repeat', 34.0, 'But a German team tried it with forty people, and found no boost.', 'But a German team tried it\nwith 40 people,\nand found no boost.'),
    ('grip', 39.5, 'Then a test of over five hundred people found wrinkled fingers need less grip on wet things.', 'Then a test of over 500 people\nfound wrinkled fingers need\nless grip on wet things.'),
    ('view', 45.0, "Here's my take: it's for better grip. Our bodies evolved it.", "Here's my take:\nit's for better grip.\nOur bodies evolved it."),
    ('end', 50.0, 'Scientists still disagree. Better grip, or just a side effect?', 'Scientists still disagree.\nBetter grip, or just\na side effect?'),
]

# 英文版的圖上標籤
LABELS = {
    '皺！': 'Wrinkly!', '實驗一': 'Experiment 1', '30 分鐘': '30 min', '皺了': 'Wrinkled', '沒皺': 'Smooth',
    '怪線索！': 'A strange clue!', '神經正常': 'Healthy', '神經受傷': 'Injured', '所以是身體自己弄皺的！': 'So the body does it!',
    '皮膚': 'Skin', '血管': 'Vessels', '放大看手指裡面': 'Inside your finger', '皺紋出現！': 'Wrinkles!',
    '皺手指': 'Wrinkled', '沒皺的手指': 'Smooth', '實驗二': 'Experiment 2', '快 12%！': '12% faster!', '2013 年　英國新堡大學': 'Newcastle University, 2013',
    '重做一次': 'Try it again', '≈': '≈', '咦？結果不一樣': 'Huh? No difference', '2014 年　長條圖為示意': '2014 · bars are illustrative',
    '再測 500 多人': '500+ people', '乾手指': 'Dry', '濕手指': 'Wet', '濕又皺': 'Wet + wrinkled', '要用的握力': 'Grip needed', '省力！': 'Less!',
    '2021 年　長條圖為示意': '2021 · bars are illustrative', '我的觀點': 'My take', '抓得更牢': 'Better grip', '只是副作用': 'Side effect',
    '影片為簡化說明': 'Simplified explanation · AI voice',
}
