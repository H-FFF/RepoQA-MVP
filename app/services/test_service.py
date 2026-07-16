import json
from pathlib import Path

from app.llm.siliconflow import chat


INDEX_DIR = Path("data/indexes")


def generate_test_suggestions(repo_id: str, target: str) -> dict:

    index_path = INDEX_DIR / f"{repo_id}.json"


    if not index_path.exists():
        return {
            "repo_id": repo_id,
            "target": target,
            "suggestions": [
                "未找到索引文件，请先执行 /repo/index。"
            ],
            "references": [],
        }


    with open(index_path, "r", encoding="utf-8") as f:
        chunks = json.load(f)



    target_lower = target.lower().strip()

    matched = []


    # --------
    # 原来的检索逻辑保留
    # --------

    for chunk in chunks:

        content = chunk.get("content", "")
        path = chunk.get("path", "")


        score = 0

        if target_lower in content.lower():
            score += 2

        if target_lower in path.lower():
            score += 2


        if score > 0:

            matched.append(
                {
                    "path": path,
                    "content": content,
                    "score": score
                }
            )


    matched.sort(
        key=lambda x:x["score"],
        reverse=True
    )


    top_chunks = matched[:5]


    references = [
        item["path"]
        for item in top_chunks
    ]



    if not top_chunks:

        return {
            "repo_id":repo_id,
            "target":target,
            "suggestions":[
                "未找到相关代码，请输入更具体模块名。"
            ],
            "references":[]
        }



    # ==========================
    # 新增 LLM 测试分析
    # ==========================


    code = "\n\n".join(
        [
            f"""
文件:
{item['path']}

代码:
{item['content']}
"""
            for item in top_chunks
        ]
    )



    prompt = f"""
你是一名高级软件测试工程师。

请根据下面代码，为目标功能生成测试分析报告。


目标功能:

{target}


代码:

------------------

{code}

------------------


要求：

1. 必须结合代码实际逻辑分析。

2. 不允许输出泛泛的测试模板。

3. 必须指出具体函数、变量、接口或者业务流程。

4. 必须包含：
   - 正常测试
   - 边界测试
   - 异常测试


请严格按照下面格式输出：



## 1. 功能分析

说明代码实现的功能。


## 2. 测试重点

列出需要重点验证的代码逻辑。


## 3. 测试用例

使用表格：

|编号|测试场景|输入|预期结果|


## 4. 异常测试

列出可能出现的问题。


"""

    print("准备调用LLM")
    print("代码长度:", len(code))

    result = chat(prompt)

    print("LLM完成")



    return {

        "repo_id":repo_id,

        "target":target,

        "suggestions":[
            result
        ],

        "references":references

    }