# 第1步：确认令牌能用
import os
import requests

headers = {
    "Authorization": f"Bearer {os.environ['NOTION_API_KEY']}",
    "Notion-Version": "2026-03-11",
}
res = requests.get("https://api.notion.com/v1/users/me", headers=headers)
print(res.status_code)  # 200 = 成功，401 = 令牌不对
print(res.json().get("name") or res.json())
