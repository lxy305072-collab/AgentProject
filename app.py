import time

import streamlit as st
from Agent.react_agent import ReactAgent

st.title("智扫通机器人智能客服")
st.divider()


if "agent" not in st.session_state:
    st.session_state["agent"] = ReactAgent()  #创建类实例

if "message" not in st.session_state:
    st.session_state["message"] = []   #历史记录保存

for message in st.session_state["message"]:
    st.chat_message(message["role"]).write(message["content"])


#用户提示词
prompt = st.chat_input()

if prompt:
    st.chat_message("user").write(prompt)
    st.session_state["message"].append({"role":"user","content":prompt})

    response_messages = []  #创建存储列表，后续在capture函数中传入该参数
    with st.spinner("智能客服思考中。。。"):
        res_stream = st.session_state["agent"].execute_stream(prompt)

        def capture(generator,cache_list):
            """捕获回复消息"""
            for chunk in generator:
                cache_list.append(chunk)  #把消息放入存储列表

                for char in chunk:  #一字一字输出，使流式效果更明显
                    time.sleep(0.01)
                    yield char

        st.chat_message("assistant").write_stream(capture(res_stream,response_messages))
        st.session_state["message"].append({"role":"assistant","content":response_messages[-1]})
        st.rerun()















