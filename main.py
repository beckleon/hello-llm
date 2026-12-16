import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # 把 .env 里的配置读进环境变量

client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("BASE_URL"),
)

response = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[{"role": "user", "content": "你好，用一句话介绍你自己"}],
)

print(f"模型说：{response.choices[0].message.content}")