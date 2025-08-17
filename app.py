
from dotenv import load_dotenv

load_dotenv()

import streamlit as st

from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage
llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)

st.title("アドバイザーWebアプリ")

st.write("##### 動作モード1: 健康アドバイザー")
st.write("健康に関する相談を入力し、「実行」ボタンを押すことで安全なアドバイスがもらえます。")
st.write("##### 動作モード2: 学習アドバイザー")
st.write("学習に関する相談を入力し、「実行」ボタンを押すことで効果的な学習方法のアドバイスがもらえます。")

selected_item = st.radio(
    "動作モードを選択してください。",
    ["健康アドバイザー", "学習アドバイザー"]
)

st.divider()

if selected_item == "健康アドバイザー":
    input_message = st.text_input(label="健康に関する相談を入力してください。")
    

else:
    input_message = st.text_input(label="学習に関する相談を入力してください。")

if st.button("実行"):
    st.divider()

    if selected_item == "健康アドバイザー":
        if input_message:
            messages = [
                SystemMessage(content="あなたは相談相手の健康を親身に考える健康アドバイザーです"),
                HumanMessage(content =input_message),
                
                ]
            result = llm(messages)
            st.write(result.content)
        else:
            st.error("テキストを入力してから「実行」ボタンを押してください。")

    else:
        if input_message:
            messages = [
                SystemMessage(content="あなたは相談相手の効率的な学習方法を親身に考えるを学習アドバイザーです"),
                HumanMessage(content =input_message),
                
                ]
            result = llm(messages)
            st.write(result.content)
        else:
            st.error("テキストを入力してから「実行」ボタンを押してください。")
