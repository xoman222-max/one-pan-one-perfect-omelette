#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — make.fun entry.

Writes one complete omelette recipe as plain text to /output/entry.txt:
exact amounts for the eggs, the fillings and the extras, step by step
cooking with times and heat, two variation ideas, and three tips for an
omelette that stays fluffy and golden and never turns rubbery.

The recipe is fixed text: the entry is the writing itself, so the program
is deterministic — every run writes the same entry.
"""

import os

RECIPE = """切開的瞬間，蛋皮像緞子一樣滑開——金黃、蓬鬆，奶油香撲上來，裡面還是半熟的嫩蛋，入口即化，刀子劃下去幾乎沒有阻力，一口咬下，先是外層的焦香，接著是裡面溫潤的蛋香。這就是一顆好歐姆蛋的樣子，十分鐘就能做到。

材料（1 人份）：雞蛋 3 顆（約 150 克）、無鹽奶油 20 克、牛奶 1 大匙（15 毫升）、蘑菇 80 克（切片）、格呂耶爾起司 30 克（刨絲）、細蔥 2 根（切碎）、鹽 1/4 小匙、現磨黑胡椒少許。另備一個 20 公分平底鍋，厚底的受熱最勻。

做法：
1. 打蛋：蛋先放室溫 10 分鐘，敲在平桌面上才不會有碎殼掉進碗裡；加鹽與牛奶，用筷子打散 30 秒，直到看不見蛋白絲，蛋液均勻細緻。
2. 炒餡：平底鍋中火，先空燒 30 秒預熱，放 10 克奶油融化，蘑菇下鍋煎 2 分鐘，不要急著翻面，先讓一面煎出焦糖色，邊緣焦黃、香氣出來就盛出備用。
3. 煎蛋：同一鍋中火，剩下的奶油融化、剛起泡還沒變褐時，倒入蛋液，靜置 5 秒讓底部稍凝，再用筷子以小圈攪動 15 秒，蛋開始凝固就停手。
4. 成形：轉小火，撒上蘑菇與起司；蛋面仍微濕時（約 30 秒後），把鍋傾斜，用刮刀把兩側蛋皮往中間折，再捲成橄欖形，關火，靠餘溫燜 20 秒。
5. 上桌：盤子先用熱水溫過，把蛋滑到盤上，表面刷一點融化奶油，撒蔥花與黑胡椒，立刻吃，趁熱吃最蓬鬆，配一片烤得焦香的酸種麵包更好。

變化：
- 煙燻鮭魚＋蒔蘿：蘑菇換成 50 克煙燻鮭魚與一小撮蒔蘿，起司改山羊乳酪，煙燻與酸味讓整顆蛋清爽起來，適合夏天，配冰鎮白酒也行，是一道可以直接上桌待客的歐姆蛋。
- 番茄羅勒＋莫札瑞拉：餡料換成 80 克對切小番茄、羅勒葉與莫札瑞拉，義式風味，番茄的酸甜平衡奶油的油脂，吃起來像一顆能切開的披薩，連不愛吃蛋的人都會想試一口。

三個訣竅：
1. 蛋先回到室溫再打：冷蛋下鍋凝固不均，外熟內生，口感一定不勻，室溫蛋受熱才同步，蛋皮才會均勻金黃，冷蛋煎出來的蛋皮一定一邊焦一邊白。
2. 奶油剛起泡就下蛋，變褐就太遲：褐色奶油帶苦味，蛋皮也會跟著變深，起泡那一刻是奶油最香的時候，下蛋的時機就看這一秒。
3. 蛋面微濕就起鍋：歐姆蛋靠餘溫完成最後凝固，等到全熟才盛盤，出鍋就變橡皮，濕一點永遠比乾一點好，寧可早十秒不要晚十秒。"""

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def build_entry() -> str:
    """Return the entry text: the fixed recipe plus a trailing newline."""
    return RECIPE.strip() + "\n"


def main() -> None:
    text = build_entry()
    assert len(text.strip()) == 963, (
        "entry must be exactly 963 characters, got %d" % len(text.strip())
    )
    assert 1 <= len(text.strip()) <= 1000, (
        "entry must be 1-1000 characters, got %d" % len(text.strip())
    )
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %s (%d characters)" % (OUTPUT_PATH, len(text.strip())))


if __name__ == "__main__":
    main()
