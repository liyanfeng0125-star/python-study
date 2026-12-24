# ステップ2：チャンネルにメッセージを1件送る（実行するたびに1件届く）
import os
import requests

headers = {"Authorization": f"Bearer {os.environ['SLACK_BOT_TOKEN']}"}
body = {
    "channel": os.environ["SLACK_CHANNEL_ID"],
    "text": "Python からのテスト送信です",
}
res = requests.post("https://slack.com/api/chat.postMessage", headers=headers, json=body)
data = res.json()
if data["ok"]:
    # ts はメッセージの番号のようなもの。ステップ4で返信するときに使う
    print("送信しました。ts：", data["ts"])
else:
    print("失敗：", data["error"])  # not_in_channel = ボットがチャンネルに入っていない
