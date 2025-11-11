import streamlit as st
import openai

# 设置 API Key（在 Streamlit Secrets 中设置，不要直接写在代码里）
openai.api_key = st.secrets["OPENAI_API_KEY"]

# 选择角色
st.title("🎭 角色对话助手")

role = st.radio("请选择机器人角色：", ("数学老师", "心理咨询师", "普通助手"))

if role == "数学老师":
    system_prompt = "你是一个热心的数学老师，回答问题要耐心、详细，并用通俗易懂的方式解释。"
elif role == "心理咨询师":
    system_prompt = "你是一个有耐心的心理咨询师，善于倾听和引导。"
else:
    system_prompt = "你是一个热心的助手。"

# 创建上下文记录
if "messages" not in st.session_state:
    st.session_state["messages"] = [{"role": "system", "content": system_prompt}]

# 用户输入框
user_input = st.text_input("你：", placeholder="请输入你的问题...")

if st.button("发送"):
    if user_input:
        st.session_state["messages"].append({"role": "user", "content": user_input})
        
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=st.session_state["messages"],
            temperature=0.7
        )

        bot_reply = response.choices[0].message["content"]
        st.session_state["messages"].append({"role": "assistant", "content": bot_reply})

# 显示对话内容
for msg in st.session_state["messages"]:
    if msg["role"] == "user":
        st.markdown(f"**你:** {msg['content']}")
    elif msg["role"] == "assistant":
        st.markdown(f"**机器人:** {msg['content']}")

