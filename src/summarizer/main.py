"""文章总结器：从命令行读入文件名，调用大模型总结文章内容。

用法（在项目根目录执行）：
    uv run summarizer article.md
"""

import os
import sys

from dotenv import load_dotenv
from openai import APITimeoutError, AuthenticationError, OpenAI, RateLimitError

load_dotenv()  # 把 .env 里的配置读进环境变量

client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("BASE_URL"),
    max_retries=int(os.getenv("MAX_RETRIES", "2")),  # 429/超时等可重试错误由 SDK 自动重试
)


ROLE = "你是一名文章总结助手。"

SYSTEM_PROMPT = (
    f"{ROLE}\n"
    "\n"
    "## 任务\n"
    "请用简体中文对用户提供的文章进行总结。\n"
    "\n"
    "## 要求\n"
    "1. 总字数不超过 200 字；\n"
    "2. 先用一句话概括文章主旨，再列出 3 个要点；\n"
    "3. 忠于原文，不添加原文中没有的信息，不做评价。\n"
    "\n"
    "## 输入\n"
    "一篇文章的全文，以用户消息的形式提供。"
)


def summarize(article: str):
    try:
        stream = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": article},
            ],
            stream=True,  # 流式输出，边生成边打印
        )
        for chunk in stream:
            if chunk.choices and chunk.choices[0].delta.content:
                print(chunk.choices[0].delta.content, end="", flush=True)
    except AuthenticationError:
        print("\n错误: API 密钥无效或未授权（401），请检查 .env 中的 API_KEY")
        sys.exit(1)
    except RateLimitError:
        print("\n错误: 请求过于频繁或额度不足（429），请稍后再试")
        sys.exit(1)
    except APITimeoutError:
        print("\n错误: 请求超时，请检查网络连接后重试")
        sys.exit(1)


def main():
    if len(sys.argv) != 2:
        print(f"用法: python {sys.argv[0]} <文件名>")
        sys.exit(1)

    filename = sys.argv[1]
    try:
        with open(filename, encoding="utf-8") as f:
            article = f.read()
    except FileNotFoundError:
        print(f"错误: 找不到文件 {filename}")
        sys.exit(1)

    summarize(article)
    print()  # 处理完成后补一个换行


if __name__ == "__main__":
    main()
