import os
import anthropic

client = anthropic.Anthropic(api_key=os.environ["STUDY_API_KEY"])
msg = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1000,
        system="你是muse。从报告中抽出：日期、机台、不良内容、数量。每项一行、格式是「项目：内容」。不要写。",
     messages=[{"role": "user", "content": "12月23日,3号机生产的零件发现划痕5个,原因是夹具松动。"}],
)
for block in msg.content:
    if block.type == "text":
        print(block.text)
        