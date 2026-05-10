from openai import OpenAI
from app.ast_checker import analyze_code
from app.rag_engine import search_knowledge
from app.prompt import SYSTEM_PROMPT

client = OpenAI()


def review_code(code):

    ast_issues = analyze_code(code)

    rag_results = search_knowledge(code)

    context = "\n".join(rag_results)

    response = client.chat.completions.create(
        model="gpt-4.1-mini",

        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },

            {
                "role": "user",
                "content": f"""
代码如下：

{code}

AST 发现的问题：

{ast_issues}

相关知识：

{context}

请给出：
1. Bug 分析
2. 优化建议
3. 修复代码
"""
            }
        ]
    )

    return response.choices[0].message.content