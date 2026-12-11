import pandas as pd
from sklearn.linear_model import LogisticRegression

# プレイデータを読み込む
df = pd.read_csv("data/play_data.csv")

# 難易度調整の結果を読み込む
adjustment_df = pd.read_csv(
    "results/adaptive_difficulty.csv"
)

# プレイヤーごとの本来の実力を取得
player_skill = df.groupby("player_id").agg({
    "actual_skill": "first"
}).reset_index()

# 調整結果に本来の実力を追加
evaluation = adjustment_df.merge(
    player_skill,
    on="player_id"
)

# 実力と難易度の差を計算
df["skill_difference"] = (
    df["actual_skill"] - df["difficulty"]
)

# クリア確率を学習するデータ
X = df[["skill_difference"]]
y = df["clear"]

# クリア確率を推定するモデルを作成
model = LogisticRegression()
model.fit(X, y)

# 調整前の実力と難易度の差
current_difference = pd.DataFrame({
    "skill_difference":
        evaluation["actual_skill"]
        - evaluation["current_difficulty"]
})

# 調整後の実力と難易度の差
new_difference = pd.DataFrame({
    "skill_difference":
        evaluation["actual_skill"]
        - evaluation["new_difficulty"]
})

# 調整前後のクリア確率を予測
current_probability = model.predict_proba(
    current_difference
)[:, 1]

new_probability = model.predict_proba(
    new_difference
)[:, 1]

# 結果を追加
evaluation["current_clear_rate"] = (
    current_probability * 100
)

evaluation["new_clear_rate"] = (
    new_probability * 100
)

# 平均クリア確率を計算
before_rate = evaluation["current_clear_rate"].mean()
after_rate = evaluation["new_clear_rate"].mean()

# 結果を表示
print("=== 難易度調整の効果検証 ===")

print("対象プレイヤー:", len(evaluation), "人")

print("\n調整前の予測クリア率:",
      round(before_rate, 2), "%")

print("調整後の予測クリア率:",
      round(after_rate, 2), "%")

print("変化:",
      round(after_rate - before_rate, 2),
      "ポイント")

# 結果をCSVに保存
evaluation.to_csv(
    "results/difficulty_evaluation.csv",
    index=False
)

print("\nプレイヤーごとの評価結果を保存しました！")
