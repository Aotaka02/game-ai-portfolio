import pandas as pd
import matplotlib.pyplot as plt

# CSVファイルを読み込む
df = pd.read_csv("data/player_data.csv")

# データの基本情報を表示
print("=== プレイヤーデータ分析 ===")
print("データ件数:", len(df))
print("平均スコア:", df["score"].mean())
print("平均プレイ時間:", df["play_time"].mean())
print("クリア率:", df["clear"].mean() * 100, "%")

# 実力ごとの平均スコア
print("\n=== 実力ごとの平均スコア ===")
print(df.groupby("skill_level")["score"].mean())

# グラフを作成
plt.figure(figsize=(8, 5))

plt.scatter(
    df["skill_level"],
    df["score"]
)

plt.xlabel("Skill Level")
plt.ylabel("Score")
plt.title("Skill Level and Score")
plt.grid(True)

# グラフを保存
plt.savefig("results/skill_score.png")

print("\nグラフを results/skill_score.png に保存しました！")
