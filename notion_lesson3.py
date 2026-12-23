# 第3步：用 for 循环往表里写入数据
import os
import requests

headers = {
    "Authorization": f"Bearer {os.environ['NOTION_API_KEY']}",
    "Notion-Version": "2026-03-11",
}
records = [
    ("外壳划伤", "2026-12-21", "冲压", 3),
    ("焊点虚焊", "2026-12-22", "焊接", 7),
    ("螺丝漏装", "2026-12-23", "组装", 1),
]

for name, day, process, count in records:
    body = {
        "parent": {
            "type": "data_source_id",
            "data_source_id": os.environ["NOTION_DATA_SOURCE_ID"],
        },
        "properties": {
            "内容": {"title": [{"text": {"content": name}}]},
            "发生日": {"date": {"start": day}},
            "工序": {"select": {"name": process}},
            "不良数": {"number": count},
            "已解决": {"checkbox": False},
        },
    }
    res = requests.post("https://api.notion.com/v1/pages", headers=headers, json=body)
    if res.status_code == 200:
        print("已写入：", name)
    else:
        print("失败：", name, res.status_code, res.json().get("message"))
