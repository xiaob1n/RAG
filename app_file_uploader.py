import streamlit as st
from knowledge_base import KonwledgeBaseSerivce

st.title("知识库更新服务")

# 上传文件
file = st.file_uploader(
    "请上传txt文件",
    type=["txt"],
    accept_multiple_files=False
)

# 防止刷新页面需要重新创建一个实例
if "service" not in st.session_state:
    st.session_state["service"]=KonwledgeBaseSerivce()

if file is not None:
    file_name = file.name
    file_type = file.type
    file_size = file.size / 1024
    
    st.subheader(f"文件名称{file_name}")
    st.write(f"文件格式：{file_type}｜文件大小：{file_size:.2f}KB")
    text = file.getvalue().decode("utf-8")
    st.write(text)
    
    result = st.session_state["service"].upload_by_str(text, file_name)
    st.write(result)
    