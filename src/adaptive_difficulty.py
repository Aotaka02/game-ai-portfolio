import pandas as pd
import joblib

# プレイデータを読み込む
df = pd.read_csv("data/play_data.csv")

# 学習済みモデルを読み込む
model = joblib.load("results/player_skill_model.pkl")

# プレイヤーごとにデータをまとめる
player_data = df.groupby("player_id").agg({
    "score": "mean",
    "difficulty": "mean",
    "clear": "mean"
}).reset_index()

# 機械学習でプレイヤーの実力を推定
X = player_data[
    ["score", "difficulty", "clear"]
]

predictions = model.predict(X)

# 結果を保存するリスト
results = []

# プレイヤーごとに難易度を決める
for i in range(len(player_data)):

    player_id = player_data.loc[i, "player_id"]

    estimated_skill = round(predictions[i])

    # 実力を1～10の範囲にする
    if estimated_skill < 1:
        estimated_skill = 1

    if estimated_skill > 10:
        estimated_skill = 10

    # 現在の平均難易度
    current_difficulty = round(
        player_data.loc[i, "difficulty"]
    )

    # 推定した実力をもとに推奨難易度を決める
    recommended_difficulty = estimated_skill

    # 1回の変更を最大1段階に制限
    if recommended_difficulty > current_difficulty:
        new_difficulty = current_difficulty + 1

    elif recommended_difficulty < current_difficulty:
        new_difficulty = current_difficulty - 1

    else:
        new_difficulty = current_difficulty

    # 難易度を1～10に制限
    if new_difficulty < 1:
        new_difficulty = 1

    if new_difficulty > 10:
        new_difficulty = 10

    # 調整内容を決める
    if new_difficulty > current_difficulty:
        adjustment = "難易度を上げる"

    elif new_difficulty < current_difficulty:
        adjustment = "難易度を下げる"

    else:
        adjustment = "難易度を維持"

    # 結果を追加
    results.append({
        "player_id": player_id,
        "estimated_skill": estimated_skill,
        "current_difficulty": current_difficulty,
        "recommended_difficulty": recommended_difficulty,
        "new_difficulty": new_difficulty,
        "adjustment": adjustment
    })

# 結果をデータフレームにする
result_df = pd.DataFrame(results)

# CSVに保存
result_df.to_csv(
    "results/adaptive_difficulty.csv",
    index=False
)

# 結果を表示
print("=== AIによる自動難易度調整（改良版） ===")

print(result_df.head(10).to_string(index=False))

print("\n調整結果")
print(result_df["adjustment"].value_counts())

print("\n難易度調整の確認")

for i in range(5):
    print(
        "プレイヤー", result_df.loc[i, "player_id"],
        "変更前:", result_df.loc[i, "current_difficulty"],
        "変更後:", result_df.loc[i, "new_difficulty"]
    )

print("\n自動難易度調整が完了しました！")
print("結果を results/adaptive_difficulty.csv に保存しました。")
