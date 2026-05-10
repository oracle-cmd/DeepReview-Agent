from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import OpenAIEmbeddings
from langchain.docstore.document import Document


docs = [
    Document(
        page_content="""
loss 不下降通常原因：
1. 学习率过大
2. 数据异常
3. 梯度爆炸
"""
    ),

    Document(
        page_content="""
CUDA out of memory:
1. batch size 过大
2. tensor 未释放
3. 模型过大
"""
    )
]


def build_vector_store():

    embeddings = OpenAIEmbeddings()

    db = FAISS.from_documents(docs, embeddings)

    db.save_local("vector_store")


def search_knowledge(query):

    embeddings = OpenAIEmbeddings()

    db = FAISS.load_local(
        "vector_store",
        embeddings,
        allow_dangerous_deserialization=True
    )

    results = db.similarity_search(query, k=2)

    return [r.page_content for r in results]