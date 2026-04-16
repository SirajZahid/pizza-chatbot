import streamlit as st
from openai import OpenAI

client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

st.title("🍕 Pizza Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

user_input = st.chat_input("Order your pizza...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    system_prompt = """
    You are a pizza shop assistant.
    Help users order pizza.

    Menu:
    - Margherita ($8)
    - Pepperoni ($10)
    - BBQ Chicken ($12)

    Ask for size and address before confirming.
    """

    response = client.chat.completions.create(
        model="gpt-5-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            *st.session_state.messages
        ]
    )

    reply = response.choices[0].message.content

    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)
