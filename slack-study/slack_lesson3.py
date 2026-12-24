# ステップ3：for ループで品質異常の記録を続けて送る
import os
import time
import requests

headers = {"Authorization": f"Bearer {os.environ['SLACK_BOT_TOKEN']}"}
records = [
    ("外装キズ", "2026-12-21", "プレス", 3),
    ("はんだ不良", "2026-12-22", "溶接", 7),
    ("ねじ締め忘れ", "2026-12-23", "組立", 1),
]

for name, day, process, count in records:
    body = {
        "channel": os.environ["SLACK_CHANNEL_ID"],
        # ステップ4で読み取れるように「｜」で区切った決まった形にする
        "text": f"【品質異常】｜{name}｜{day}｜{process}｜{count}",
    }
    res = requests.post("https://slack.com/api/chat.postMessage", headers=headers, json=body)
    data = res.json()
    if data["ok"]:
        print("送信しました：", name)
    else:
        print("失敗：", name, data["error"])
    time.sleep(1)  # 同じチャンネルへの送信は1秒に1件くらいまで
