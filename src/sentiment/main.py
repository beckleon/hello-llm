"""短文本情绪判断器：从命令行读入一句话或一段短评，调用大模型判断情绪并输出标签和理由。

用法（在项目根目录执行）：
    uv run sentiment "这家店的服务太差了，再也不来了"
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


ROLE = "你是一名短文本情绪分析助手。"

SYSTEM_PROMPT = (
    f"{ROLE}\n"
    "\n"
    "## 任务\n"
    "请判断用户提供的一句话或短评的情绪倾向。\n"
    "\n"
    "## 要求\n"
    "1. 第一行输出情绪标签，只能是「正面」「负面」「中性」三者之一；\n"
    "2. 第二行用一句话简要说明判断理由；\n"
    "3. 仅依据文字内容判断，不引入原文以外的假设。\n"
    "\n"
    "## 输入\n"
    "一句话或一段短评，以用户消息的形式提供。"
)


def analyze(text: str):
    try:
        stream = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": text},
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
        print(f'用法: {sys.argv[0]} "一句话或短评"')
        sys.exit(1)

    analyze(sys.argv[1])
    print()  # 处理完成后补一个换行


if __name__ == "__main__":
    main()
