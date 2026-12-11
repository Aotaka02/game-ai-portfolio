import pandas as pd
import random

# 毎回同じデータを作れるようにする
random.seed(42)

# プレイヤーデータを保存するリスト
players = []

# 100人分のデータを作成
for i in range(100):

    # プレイヤーの実力（1～10）
    skill_level = random.randint(1, 10)

    # ゲームの難易度（1～10）
    difficulty = random.randint(1, 10)

    # スコアを計算
    score = skill_level * 100 - difficulty * 30
    score += random.randint(-50, 50)

    # スコアがマイナスにならないようにする
    if score < 0:
        score = 0

    # プレイ時間（秒）
    play_time = random.randint(60, 300)

    # クリア判定
    if skill_level + random.randint(-2, 2) >= difficulty:
        clear = 1
    else:
        clear = 0

    # データを追加
    player = {
        "player_id": i + 1,
        "skill_level": skill_level,
        "difficulty": difficulty,
        "score": score,
        "play_time": play_time,
        "clear": clear
    }

    players.append(player)

# pandasで表にする
df = pd.DataFrame(players)

# CSVファイルとして保存
df.to_csv("data/player_data.csv", index=False)

print("100人分のプレイヤーデータを作成しました！")
print(df.head(10))
print("\nデータ件数:", len(df))
print("平均スコア:", df["score"].mean())
print("クリア率:", df["clear"].mean() * 100, "%")
