import pandas as pd
import random

random.seed(42)

players = []

# 100人のプレイヤーを作成
for player_id in range(1, 101):

    # プレイヤーの本来の実力
    actual_skill = random.randint(1, 10)

    # 1人につき10回プレイ
    for play_number in range(1, 11):

        # ゲームの難易度
        difficulty = random.randint(1, 10)

        # スコアを計算
        score = actual_skill * 100 - difficulty * 30
        score += random.randint(-50, 50)

        if score < 0:
            score = 0

        # クリア判定
        if actual_skill + random.randint(-2, 2) >= difficulty:
            clear = 1
        else:
            clear = 0

        # プレイ結果を保存
        play = {
            "player_id": player_id,
            "play_number": play_number,
            "actual_skill": actual_skill,
            "difficulty": difficulty,
            "score": score,
            "clear": clear
        }

        players.append(play)

# CSVに保存
df = pd.DataFrame(players)

df.to_csv("data/play_data.csv", index=False)

print("プレイデータを作成しました！")
print(df.head(10))
print("\nプレイヤー数:", df["player_id"].nunique())
print("プレイ回数:", len(df))
