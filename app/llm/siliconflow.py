from pathlib import Path
from dotenv import load_dotenv
import os
from openai import OpenAI


# 项目根目录
BASE_DIR = Path(__file__).resolve().parents[2]

load_dotenv(
    BASE_DIR / ".env"
)


api_key = os.getenv("SILICONFLOW_API_KEY")


# 创建客户端
client = OpenAI(
    api_key=api_key,
    base_url="https://api.siliconflow.cn/v1",
    timeout=120.0
)



def chat(prompt):

    print("开始调用LLM")
    print("prompt长度:", len(prompt))


    response = client.chat.completions.create(

        model="Qwen/Qwen2.5-7B-Instruct",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.3,

        max_tokens=500
    )


    print("LLM返回")

    return response.choices[0].message.content