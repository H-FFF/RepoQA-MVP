import json
from pathlib import Path

from app.llm.siliconflow import chat


INDEX_DIR = Path("data/indexes")


def load_index(repo_id: str):
    """
    加载仓库索引
    """

    index_path = INDEX_DIR / f"{repo_id}.json"

    if not index_path.exists():
        return []

    with open(
        index_path,
        "r",
        encoding="utf-8"
    ) as f:
        return json.load(f)



def search_chunks(chunks, question, top_k=5):
    """
    简单关键词检索

    后续可以替换成:
    - embedding
    - vector database
    """

    results = []

    keywords = list(
        set(
            question.replace(
                "是什么",
                ""
            )
        )
    )


    for chunk in chunks:

        content = chunk.get(
            "content",
            ""
        )

        score = 0


        for word in keywords:

            if word in content:
                score += 1


        if score > 0:
            results.append(
                (
                    score,
                    chunk
                )
            )


    results.sort(
        key=lambda x:x[0],
        reverse=True
    )


    return [
        item[1]
        for item in results[:top_k]
    ]



def ask_repo(
        repo_id: str,
        question: str,
        mode="qa"
):

    """
    仓库问答
    """


    # 1.加载索引

    chunks = load_index(repo_id)


    if not chunks:

        return {
            "repo_id": repo_id,
            "question": question,
            "answer":
                "没有找到对应仓库索引，请先执行 /repo/index。",
            "references": [],
            "matched_chunks": 0
        }



    # 2.检索相关代码

    top_chunks = search_chunks(
        chunks,
        question
    )


    references = list(
        set(
            [
                chunk["path"]
                for chunk in top_chunks
            ]
        )
    )



    # 3.生成上下文

    context = ""


    for chunk in top_chunks:

        context += (
            "\n\n"
            "文件:"
            + chunk["path"]
            + "\n"
            + chunk["content"]
        )



    # 4.构造Prompt

    prompt = f"""
你是一个专业的软件代码分析助手。

你的任务是根据代码上下文回答用户问题。

必须遵守：

1. 只能根据提供的代码回答。
2. 不允许编造不存在的函数、变量和功能。
3. 如果代码中没有相关信息，请明确回答“不确定”。
4. 回答使用中文。
5. 回答时说明涉及的文件。


代码上下文：

----------------
{context}
----------------


用户问题：

{question}


请给出准确简洁的分析：
"""



    # 5.调用大模型

    answer = chat(prompt)



    # 6.返回结果

    return {

        "repo_id": repo_id,

        "question": question,

        "answer": answer,

        "references": references,

        "matched_chunks": len(top_chunks)

    }