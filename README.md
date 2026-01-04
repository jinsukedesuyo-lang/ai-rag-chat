# 📑 社内ドキュメント特化型 RAG チャットボット

大量の PDF 資料をアップロードし、その内容に基づいて AI が回答を生成する RAG（検索拡張生成）アプリです。

## 🌟 主な機能
- **PDF アップロード**: 独自のドキュメントを読み込み、即座に知識ベース化。
- **意味ベースの検索**: キーワード一致だけでなく、文脈を理解した検索（Vector Search）。
- **最新 AI の活用**: GPT-4o-mini を使用し、低コストかつ高精度な回答を実現。

## 🛠 使用技術
- **Language**: Python 3.11+
- **Framework**: LangChain
- **UI**: Streamlit
- **Vector DB**: ChromaDB
- **LLM**: OpenAI (GPT-4o-mini)

## 🏗️ 仕組み (RAG Architecture)
1. **Load**: `PyPDFLoader` で PDF をテキスト化。
2. **Chunk**: `CharacterTextSplitter` で文章を 1000 文字単位に分割。
3. **Embed**: `OpenAIEmbeddings` で文章をベクトル（数値）に変換。
4. **Store**: `Chroma` データベースにベクトルを保存。
5. **Retrieve & Generate**: 質問に関連するチャンクを抽出（Retrieval）し、AI が回答を生成。

## 🚀 セットアップ
1. ライブラリのインストール
   ```bash
   pip install langchain langchain-openai langchain-community langchain-classic chromadb pypdf streamlit python-dotenv