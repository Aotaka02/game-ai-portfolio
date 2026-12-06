import pandas as pd

data={
    "player":["player1","Player2","Player3","Player4","Player5 "],
    "score":[100,200,300,400,500],
    "clear":[0,1,1,1,0],
    "play_time":[120,90,100,60,110]
}

df = pd.DataFrame(data)

print("==プレイヤー成績==")
print(df)

average_score=df["score"].mean()

print("\n==分析結果==")
print("平均スコア:",average_score)

clear_rate = df["clear"].mean()*100

print("クリア率:",clear_rate,"%")