# 第2步：在你的 Notion 页面里新建一张「品质异常记录」表（只运行一次）
import os
import requests

headers = {
    "Authorization": f"Bearer {os.environ['NOTION_API_KEY']}",
    "Notion-Version": "2026-03-11",
}
body = {
    "parent": {"type": "page_id", "page_id": os.environ["NOTION_PAGE_ID"]},
    "title": [{"type": "text", "text": {"content": "品质异常记录（API）"}}],
    "initial_data_source": {
        "properties": {
            "内容": {"type": "title", "title": {}},
            "发生日": {"type": "date", "date": {}},
            "工序": {
                "type": "select",
                "select": {"options": [{"name": "冲压"}, {"name": "焊接"}, {"name": "组装"}]},
            },
            "不良数": {"type": "number", "number": {"format": "number"}},
            "已解决": {"type": "checkbox", "checkbox": {}},
        }
    },
}
res = requests.post("https://api.notion.com/v1/databases", headers=headers, json=body)
data = res.json()
if res.status_code == 200:
    print("成功！下一步要用的 ID：", data["data_sources"][0]["id"])
else:
    print("失败：", res.status_code, data.get("message"))
