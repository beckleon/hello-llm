"""hello-llm：最简单的 LLM 调用示例。

用法（在项目根目录执行）：
    uv run hello-llm
"""

import os

from dotenv import load_dotenv
from openai import OpenAI


def main() -> None:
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


if __name__ == "__main__":
    main()
