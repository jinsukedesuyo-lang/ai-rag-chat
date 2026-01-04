import streamlit as st
from dotenv import load_dotenv
import os
from rag_engine import create_vector_db, ask_question

load_dotenv() 

st.set_page_config(page_title="社内ドキュメントQA", page_icon="📑")
st.title("📑 社内ドキュメントRAGチャット")

# 1. ファイルアップローダー
uploaded_file = st.file_uploader("PDFファイルをアップロードしてください", type="pdf")

if uploaded_file:
    # 一時的に保存
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    # 2. ベクトルDB作成（初回のみ、またはキャッシュ）
    if "vector_db" not in st.session_state:
        with st.spinner("ドキュメントを読み込み中..."):
            st.session_state.vector_db = create_vector_db("temp.pdf")
            st.success("準備完了！")

    # 3. チャットインターフェース
    query = st.text_input("ドキュメントについて質問してください")
    if query:
        with st.spinner("AIが回答を生成中..."):
            answer = ask_question(st.session_state.vector_db, query)
            st.markdown(f"### 🤖 回答\n{answer}")