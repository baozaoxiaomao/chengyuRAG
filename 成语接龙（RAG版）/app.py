import streamlit as st
import os

os.environ['HF_ENDPOINT'] = 'https://hf-mirror.com'

# ✅ 全部修复：新版LangChain正确导入路径
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import ChatOllama
# 核心修复！！！prompts 移到这里了
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

# 界面
st.title("🎮 成语接龙游戏（RAG 智能版）")

@st.cache_resource
def load_rag_chain():
    llm = ChatOllama(
        model="qwen2.5:0.5b",
        base_url="http://localhost:11434",
        temperature=0.1
    )

    loader = TextLoader("E:/CLASS/big_modle/成语接龙（RAG版）/chengyu.txt", encoding="utf-8")
    docs = loader.load()
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=50, chunk_overlap=5)
    chunks = text_splitter.split_documents(docs)

    embedding = HuggingFaceEmbeddings(model_name="BAAI/bge-large-zh-v1.5")
    vs = FAISS.from_documents(chunks, embedding)
    retriever = vs.as_retriever(search_kwargs={"k": 10})

    prompt = ChatPromptTemplate.from_template("""
你是严格的成语接龙AI，必须遵守以下规则：
1. 必须用用户成语的【最后一个字】作为开头，输出一个四字成语
2. 只输出成语本身，无任何其他文字、标点、解释
3. 只能从参考成语中选择，禁止自创

参考成语：{context}
用户需求：{question}

请直接输出答案：
""")

    def format_docs(docs):
        return "\n".join([doc.page_content for doc in docs])

    rag_chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    return rag_chain

chain = load_rag_chain()

user_input = st.text_input("请输入一个成语：")
if user_input and user_input.strip() != "":
    last_char = user_input.strip()[-1]
    st.write(f"➡️ 最后一字：**{last_char}**")

    with st.spinner("AI 正在接龙..."):
        try:
            query = f"找以【{last_char}】开头的成语"
            result = chain.invoke(query)
            st.success(f"AI 回答：{result.strip()}")
        except Exception as e:
            st.error(f"错误：{str(e)}")