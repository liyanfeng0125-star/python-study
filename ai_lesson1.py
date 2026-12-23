import os
import anthropic

client = anthropic.Anthropic(api_key=os.environ["STUDY_API_KEY"])
msg = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1000,
    messages=[{"role": "user", "content": "用一句话说明FDE"}],
)
for block in msg.content:
    if block.type == "text":
        print(block.text)