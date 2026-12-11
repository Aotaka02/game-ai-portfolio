import pandas as pd
import joblib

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

# 学習に使うデータ
X = player_data[
    ["score", "difficulty", "clear"]
]

# 正解となる実力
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
predictions = model.predict(X_test)

# 予測精度を計算する
error = mean_absolute_error(y_test, predictions)

# 予測結果を表示する
print("=== 機械学習による実力推定 ===")

for i in range(len(predictions)):
    print(
        "本来の実力:", y_test.iloc[i],
        "予測した実力:", round(predictions[i], 2)
    )

print("\nテスト人数:", len(y_test))
print("平均絶対誤差:", round(error, 2))

# モデルを保存する
joblib.dump(model, "results/player_skill_model.pkl")

print("\n学習済みモデルを保存しました！")
