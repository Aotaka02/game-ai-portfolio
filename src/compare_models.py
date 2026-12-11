import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

# プレイデータを読み込む
df = pd.read_csv("data/play_data.csv")

# プレイヤーごとにデータをまとめる
player_data = df.groupby("player_id").agg({
    "score": "mean",
    "difficulty": "mean",
    "clear": "mean",
    "actual_skill": "first"
}).reset_index()

# 機械学習に使うデータ
X = player_data[["score", "difficulty", "clear"]]
y = player_data["actual_skill"]

# 学習用とテスト用に分ける
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# 機械学習モデルを作る
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

# 学習する
model.fit(X_train, y_train)

# テストデータで予測する
ml_predictions = model.predict(X_test)

# ルールベース方式の予測
rule_predictions = []

for player_id in X_test.index:
    player_id = player_data.loc[player_id, "player_id"]

    # 対象プレイヤーのデータを取り出す
    player_plays = df[df["player_id"] == player_id]

    # クリアしたプレイだけを取り出す
    clear_plays = player_plays[player_plays["clear"] == 1]

    # クリア率を計算
    clear_rate = player_plays["clear"].mean()

    # クリア時の平均難易度
    if len(clear_plays) > 0:
        average_difficulty = clear_plays["difficulty"].mean()
    else:
        average_difficulty = 0

    # ルールベース方式で実力を推定
    estimated_skill = clear_rate * 5 + average_difficulty * 0.5
    estimated_skill = round(estimated_skill)

    if estimated_skill < 1:
        estimated_skill = 1

    if estimated_skill > 10:
        estimated_skill = 10

    rule_predictions.append(estimated_skill)

# それぞれの平均誤差を計算
rule_error = mean_absolute_error(y_test, rule_predictions)
ml_error = mean_absolute_error(y_test, ml_predictions)

# 結果を表示
print("=== 推定方法の比較 ===")
print("テスト人数:", len(y_test))

print("\nルールベース方式の平均誤差:", round(rule_error, 2))
print("機械学習方式の平均誤差:", round(ml_error, 2))

print("\n=== 比較結果 ===")

if ml_error < rule_error:
    print("機械学習方式の方が誤差が小さいです！")
elif ml_error > rule_error:
    print("ルールベース方式の方が誤差が小さいです！")
else:
    print("両方の誤差は同じです！")

# 比較結果を保存
comparison = pd.DataFrame({
    "actual_skill": y_test.values,
    "rule_prediction": rule_predictions,
    "ml_prediction": ml_predictions
})

comparison.to_csv("results/model_comparison.csv", index=False)

print("\n比較結果を保存しました！")
