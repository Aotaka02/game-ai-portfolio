import pandas as pd

# 元のプレイデータを読み込む
play_data = pd.read_csv("data/play_data.csv")

# 推定結果を読み込む
estimated_data = pd.read_csv("results/estimated_skill.csv")

# プレイヤーごとの本来の実力を取り出す
actual_data = play_data[
    ["player_id", "actual_skill"]
].drop_duplicates()

# 本来の実力と推定結果を結合
result = pd.merge(
    actual_data,
    estimated_data,
    on="player_id"
)

# 誤差を計算
result["error"] = (
    result["estimated_skill"] - result["actual_skill"]
).abs()

# 完全一致した人数
correct_count = len(
    result[result["error"] == 0]
)

# 誤差が1以内の人数
within_one_count = len(
    result[result["error"] <= 1]
)

# 平均誤差
average_error = result["error"].mean()

# 結果を表示
print("=== 実力推定の精度検証 ===")
print(result.head(10))

print("\n検証した人数:", len(result))
print("完全一致した人数:", correct_count)
print("誤差1以内の人数:", within_one_count)
print("平均誤差:", average_error)

print(
    "完全一致率:",
    correct_count / len(result) * 100,
    "%"
)

print(
    "誤差1以内の割合:",
    within_one_count / len(result) * 100,
    "%"
)

# 検証結果を保存
result.to_csv("results/skill_evaluation.csv", index=False)

print("\n検証結果を保存しました！")
