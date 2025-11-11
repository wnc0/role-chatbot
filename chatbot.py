# 导入 AI 工具
import openai

# 填写你的 OpenAI API Key
openai.api_key = "在这里粘贴你的API_KEY"

# 选择角色
print("请选择机器人角色：")
print("1. 数学老师")
print("2. 心理咨询师")
choice = input("输入数字选择角色: ")

if choice == "1":
    system_prompt = "你是一个热心的数学老师，回答问题要耐心、详细，并用通俗易懂的方式解释。"
elif choice == "2":
    system_prompt = "你是一个有耐心的心理咨询师，善于倾听和引导。"
else:
    system_prompt = "你是一个热心的助手。"

# 创建对话记录
messages = [{"role": "system", "content": system_prompt}]

# 循环对话
while True:
    user_input = input("你: ")
    if user_input.lower() in ["退出", "q", "exit"]:
        print("聊天结束")
        break
    messages.append({"role": "user", "content": user_input})
    
    # 调用 OpenAI API
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",  # 可换成 gpt-3.5-turbo
        messages=messages,
        temperature=0.7
    )
    
    bot_reply = response.choices[0].message['content']
    print("机器人:", bot_reply)
    
    # 保存机器人回答到上下文
    messages.append({"role": "assistant", "content": bot_reply})
