# 第4步：查出未解决、不良数 3 个以上的记录，从多到少排列
import os
import requests

headers = {
    "Authorization": f"Bearer {os.environ['NOTION_API_KEY']}",
    "Notion-Version": "2026-03-11",
}
url = f"https://api.notion.com/v1/data_sources/{os.environ['NOTION_DATA_SOURCE_ID']}/query"
body = {
    "filter": {
        "and": [
            {"property": "已解决", "checkbox": {"equals": False}},
            {"property": "不良数", "number": {"greater_than_or_equal_to": 3}},
        ]
    },
    "sorts": [{"property": "不良数", "direction": "descending"}],
}
res = requests.post(url, headers=headers, json=body)
data = res.json()
if res.status_code == 200:
    # 一次最多返回 100 条；更多时要用 next_cursor 继续取
    for row in data["results"]:
        p = row["properties"]
        name = "".join(t["plain_text"] for t in p["内容"]["title"])
        process = p["工序"]["select"]
        print(name, process["name"] if process else "（未填）", p["不良数"]["number"])
else:
    print("失败：", res.status_code, data.get("message"))
