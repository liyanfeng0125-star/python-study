# ステップ4：メッセージを読み取り、不良数3個以上を多い順に並べ、最多の1件に返信する
import os
import requests

headers = {"Authorization": f"Bearer {os.environ['SLACK_BOT_TOKEN']}"}
channel = os.environ["SLACK_CHANNEL_ID"]

# 読み取りは GET。新しい順に最大100件
res = requests.get(
    "https://slack.com/api/conversations.history",
    headers=headers,
    params={"channel": channel, "limit": 100},
)
data = res.json()
if not data["ok"]:
    print("失敗：", data["error"])  # missing_scope = 権限が足りない
    raise SystemExit

rows = []
for message in data["messages"]:
    text = message.get("text", "")
    if not text.startswith("【品質異常】｜"):
        continue  # ステップ3で送ったもの以外は飛ばす
    _, name, day, process, count = text.split("｜")
    if int(count) >= 3:
        rows.append({"name": name, "process": process, "count": int(count), "ts": message["ts"]})

rows.sort(key=lambda row: row["count"], reverse=True)
for row in rows:
    print(row["name"], row["process"], row["count"])

if rows:
    # thread_ts を付けると、そのメッセージへの返信（スレッド）になる
    body = {"channel": channel, "thread_ts": rows[0]["ts"], "text": "不良数が最多です。確認をお願いします。"}
    data = requests.post("https://slack.com/api/chat.postMessage", headers=headers, json=body).json()
    print("返信しました" if data["ok"] else f"返信に失敗：{data['error']}")
