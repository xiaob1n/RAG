import os
import config_data
import hashlib
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from datetime import datetime

def check_md5(md5_str:str):
    if not os.path.exists(config_data.md5_path):
        # 检查是否存在md5记录文件
        open(config_data.md5_path, "w", encoding="utf-8").close
        return False
    else:
        # 检查此文件是否已经上传过，true为已上传，false为未上传
        for line in open(config_data.md5_path, "r", encoding="utf-8").readlines():
            line = line.strip()
            if md5_str == line:
                return True
        save_md5(md5_str)
        return False

def save_md5(md5_str:str):
    open(config_data.md5_path, "a", encoding="utf-8").write(md5_str+"\n")

def get_string_md5(input_str:str):
    str_byts = input_str.encode(encoding="utf-8")
    md5_obj = hashlib.md5()
    md5_obj.update(str_byts)
    md5_hex = md5_obj.hexdigest()
    return md5_hex


class KonwledgeBaseSerivce(object):
    def __init__(self):
        os.makedirs(config_data.persist_directory,exist_ok=True)
        self.chroma = Chroma(
            collection_name=config_data.connection_name,
            embedding_function=DashScopeEmbeddings(model="text-embedding-v4"),
            persist_directory=config_data.persist_directory
        )
        self.spliter = RecursiveCharacterTextSplitter(
            chunk_size=config_data.chunk_size,
            chunk_overlap=config_data.chunk_overlap,
            separators=config_data.separators,
            length_function=len,
        )
        
    def upload_by_str(self, data:str, file_name):
        md5_str = get_string_md5(data)
        if check_md5(md5_str):
            return "[跳过]内容已经存在字符串中"
        
        # 检查文本长度是否需要分割，并保证类型统一
        if len(data) > config_data.max_split_char_num:
            konwledge_chunks = self.spliter.split_text(data)
        else:
            konwledge_chunks = [data]
            
        metadata={
            "source":file_name,
            "create_time":datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }    
        self.chroma.add_texts(konwledge_chunks,metadatas=[metadata for _ in konwledge_chunks])
        
        save_md5(md5_str)
        
        return "[成功]内容已成功载入向量库"