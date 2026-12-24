# ステップ1：トークンが使えるか確認する
import os
import requests

headers = {"Authorization": f"Bearer {os.environ['SLACK_BOT_TOKEN']}"}
res = requests.post("https://slack.com/api/auth.test", headers=headers)
data = res.json()

# Slack は失敗しても status_code が 200 のことが多い。必ず "ok" を見る（Notion との違い）
print(res.status_code)
if data["ok"]:
    print("成功！ワークスペース：", data["team"], "／ボット名：", data["user"])
else:
    print("失敗：", data["error"])  # invalid_auth = トークンが違う
