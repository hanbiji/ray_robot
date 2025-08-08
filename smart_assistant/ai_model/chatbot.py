import os
from openai import OpenAI, RateLimitError, APIError

# --- 用户配置 ---
# 请确保您已经设置了 OPENAI_API_KEY 环境变量。
# 在终端中运行: export OPENAI_API_KEY='您的API密钥'
# 或者，您可以直接在这里取消注释并设置您的密钥（不推荐用于生产环境）:
# os.environ['OPENAI_API_KEY'] = '您的API密钥'
# ---

def get_ai_response(user_prompt: str, model: str = "gpt-3.5-turbo") -> str:
    """
    连接到 OpenAI 获取 AI 回复。

    Args:
        user_prompt (str): 用户的文本输入。
        model (str): 要使用的模型名称。

    Returns:
        str: AI 的文本回复。如果发生错误则返回提示信息。
    """
    try:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            return "错误：OPENAI_API_KEY 环境变量未设置。请设置您的 API 密钥。"

        client = OpenAI(api_key=api_key)

        print("正在请求 AI 回复...")

        # 创建聊天请求
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "你是一个充满耐心和创造力的儿童学习助手，请用简单、友好、鼓励性的语言回答问题。",
                },
                {
                    "role": "user",
                    "content": user_prompt,
                }
            ],
            model=model,
        )

        response = chat_completion.choices[0].message.content
        print(f"AI 回复: {response}")
        return response

    except RateLimitError:
        error_message = "错误：已达到 OpenAI API 的速率限制。请稍后再试。"
        print(error_message)
        return error_message
    except APIError as e:
        error_message = f"错误：OpenAI API 返回错误。{e}"
        print(error_message)
        return error_message
    except Exception as e:
        error_message = f"发生未知错误: {e}"
        print(error_message)
        return error_message

if __name__ == '__main__':
    # 用于直接测试此模块
    print("--- AI 聊天机器人模块测试 ---")

    # 检查 API Key 是否设置
    if not os.getenv("OPENAI_API_KEY"):
        print("\n警告：OPENAI_API_KEY 环境变量未设置。")
        print("请先在终端执行 export OPENAI_API_KEY='您的密钥' 再运行测试。")
    else:
        test_prompt = "为什么天空是蓝色的？"
        print(f"测试问题: {test_prompt}")
        ai_response = get_ai_response(test_prompt)
        print("\n--- 测试结果 ---")
        print(f"最终回复: {ai_response}")
