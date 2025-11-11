import streamlit as st
from openai import OpenAI

# -----------------------
# 初始化 API Key
# -----------------------
# 请确保你在 Streamlit Cloud 的 Secrets 中添加了：
# OPENAI_API_KEY = "sk-xxxxxx"
client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

# -----------------------
# 页面标题
# -----------------------
st.title("🎭 角色对话助手")

# -----------------------
# 角色选择
# -----------------------
role = st.radio("请选择机器人角色：", ("数学老师", "心理咨询师", "普通助手"))

if role == "数学老师":
    system_prompt = "你是一个热心的数学老师，回答问题要耐心、详细，并用通俗易懂的方式解释。"
elif role == "心理咨询师":
    system_prompt = "你是一个有耐心的心理咨询师，善于倾听和引导。"
else:
    system_prompt = "你是一个热心的助手。"

# -----------------------
# 初始化对话上下文
# -----------------------
if "messages" not in st.session_state:
    st.session_state["messages"] = [{"role": "system", "content": system_prompt}]

# -----------------------
# 用户输入
# -----------------------
user_input = st.text_input("你：", placeholder="请输入你的问题...")

if st.button("发送"):
    if user_input:
        st.session_state["messages"].append({"role": "user", "content": user_input})
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=st.session_state["messages"],
                temperature=0.7
            )
            bot_reply = response.choices[0].message.content
            st.session_state["messages"].append({"role": "assistant", "content": bot_reply})
        except Exception as e:
            st.error(f"发生错误：{e}")

# -----------------------
# 显示聊天记录
# -----------------------
for msg in st.session_state["messages"]:
    if msg["role"] == "user":
        st.markdown(f"**你:** {msg['content']}")
    elif msg["role"] == "assistant":
        st.markdown(f"**机器人:** {msg['content']}")


