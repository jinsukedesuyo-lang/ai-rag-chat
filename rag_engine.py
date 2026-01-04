import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain_classic.chains import RetrievalQA

def create_vector_db(file_path):
    """PDFを読み込んで意味のまとまりとして保存する"""
    # １．PDF読み込み
    loader = PyPDFLoader(file_path)
    documents = loader.load()

    #２．文章を適切な長さに分割（1000文字ずつ、前後100文字を重ねて文脈を維持）
    text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    docs = text_splitter.split_documents(documents)

    #３．OpenAIの技術で文章を数値化（Embedding）して保存
    embeddings = OpenAIEmbeddings()
    vector_db = Chroma.from_documents(
        documents=docs,
        embedding=embeddings,
        persist_directory="./chroma_db"
    )
    return vector_db

def ask_question(vector_db, query):
    """保存したデータから答えを探して回答する"""
    llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)

    #検索して回答する仕組み
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vector_db.as_retriever()
    )

    response = qa_chain.invoke(query)
    return response["result"]