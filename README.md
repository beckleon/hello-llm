# hello-llm

大语言模型（LLM）入门实战项目，基于 OpenAI SDK 调用大模型 API，包含四个示例程序：

- **hello-llm**：最简单的 LLM 调用示例，向模型发送一句话并打印回复
- **summarizer**：文章总结器，从命令行读入一个文件，调用大模型总结文章内容并输出
- **translator**：口语化翻译器，从命令行读入一个文件，调用大模型翻译文章并输出口语化的中文译文
- **sentiment**：短文本情绪判断器，从命令行读入一句话或短评，输出情绪标签（正面/负面/中性）和简要理由

## 项目结构

```
hello-llm/
├── .env.example        # 配置模板
├── english_article.md  # 英文测试样例（一篇关于 AI 的短文）
├── pyproject.toml      # 项目依赖与命令入口
└── src/
    ├── hello_llm/      # hello-llm 程序
    │   └── main.py
    ├── summarizer/     # summarizer 程序
    │   └── main.py
    ├── translator/     # translator 程序
    │   └── main.py
    └── sentiment/      # sentiment 程序
        └── main.py
```

## 环境准备

1. 安装 [uv](https://docs.astral.sh/uv/)（Python 包管理工具）

2. 复制配置模板并填入你的 API 信息：

   ```bash
   cp .env.example .env
   ```

   `.env` 包含以下配置项：

   | 配置项       | 说明                                  |
   | ------------ | ------------------------------------- |
   | `API_KEY`    | 大模型 API 密钥                      |
   | `BASE_URL`   | 大模型 API 地址                      |
   | `MODEL`      | 模型名称                              |
   | `MAX_RETRIES`| 请求失败重试次数（可选，默认 2）      |

3. 安装依赖：

   ```bash
   uv sync
   ```

## 运行方式

在项目根目录下执行：

```bash
# hello-llm：最简单的 LLM 调用示例
uv run hello-llm

# summarizer：文章总结器，传入要总结的文件名
uv run summarizer article.md

# translator：口语化翻译器，传入要翻译的文件名
uv run translator english_article.md

# sentiment：短文本情绪判断器，传入一句话或短评（注意用引号包起来）
uv run sentiment "这家店的服务太差了，再也不来了"
```

仓库自带英文测试样例 `english_article.md`（一篇关于 AI 的短文），可以直接用它体验 translator 的口语化翻译效果。
