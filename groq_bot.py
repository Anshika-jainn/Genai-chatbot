from dotenv import load_dotenv 
import streamlit as st
load_dotenv()

import os 
from groq import Groq

llm = Groq(api_key = os.getenv( "GROQ_API_KEY"))
st.set_page_config(page_title="GPT",page_icon="🤖",layout="wide")

#Title

st.markdown("## Welcome, Anshika!✨")
st.markdown("💬Ask anything… AI is ready to help")
st.divider()

if "messages" not in st.session_state:
   st.session_state["messages"] = []

for msg in st.session_state["messages"]:
   role = msg["role"]
   content = msg["content"]
   st.chat_message(role).markdown(content)
user_input= st.chat_input("💭What's on your mind...")
if user_input:
  st.chat_message("user").markdown(user_input)
  st.session_state["messages"].append({
                "role" : "user",
                "content" : user_input
            })
  res = llm.chat.completions.create(model = "openai/gpt-oss-20b", 
                                  messages=st.session_state["messages"])
  answer = res.choices[0].message.content    
  st.session_state["messages"].append({
                "role" : "assistant",
                "content" : answer
            })
  st.chat_message("assistant").markdown(answer)
with st.sidebar:
    if st.button("✨ New Chat"):
        st.session_state.messages = []
        st.rerun()