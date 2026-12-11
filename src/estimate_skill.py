import pandas as pd

# プレイデータを読み込む
df = pd.read_csv("data/play_data.csv")

# プレイヤーごとに実力を推定
results = []

for player_id in range(1, 101):

    # 対象プレイヤーのデータを取り出す
    player_data = df[df["player_id"] == player_id]

    # クリアしたプレイだけを取り出す
    clear_data = player_data[player_data["clear"] == 1]

    # クリア率を計算
    clear_rate = player_data["clear"].mean()

    # クリアしたときの難易度の平均
    if len(clear_data) > 0:
        average_difficulty = clear_data["difficulty"].mean()
    else:
        average_difficulty = 0

    # 実力を計算
    estimated_skill = clear_rate * 5 + average_difficulty * 0.5

    # レベルを1～10に調整
    estimated_skill = round(estimated_skill)

    if estimated_skill < 1:
        estimated_skill = 1

    if estimated_skill > 10:
        estimated_skill = 10

    # 結果を保存
    result = {
        "player_id": player_id,
        "clear_rate": clear_rate,
        "average_difficulty": average_difficulty,
        "estimated_skill": estimated_skill
    }

    results.append(result)

# 表にする
result_df = pd.DataFrame(results)

# CSVに保存
result_df.to_csv("results/estimated_skill.csv", index=False)

print("=== プレイヤー実力推定結果 ===")
print(result_df.head(10))

print("\n推定したプレイヤー数:", len(result_df))
print("平均推定レベル:", result_df["estimated_skill"].mean())
