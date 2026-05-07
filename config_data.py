md5_path = "./md5.txt"

connection_name = "rag"
persist_directory="./chroma_db"

chunk_size=1000
chunk_overlap=100
separators=["\n\n",".","!","?","。","！","？",""," "]
max_split_char_num=1000 #文本分割阈值

similarity_threshold=2

embedding_model = "text-embedding-v4"

model_name = "qwen-plus"

session_config = {
    "configurable": {
        "session_id": "user_001"
    }
}