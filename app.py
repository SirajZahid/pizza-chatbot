import streamlit as st

st.title("🍕 Pizza Chatbot (Free Version)")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "order" not in st.session_state:
    st.session_state.order = {}

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

def bot_reply(text):
    text = text.lower()

    if "menu" in text:
        return "Menu:\n- Margherita ($8)\n- Pepperoni ($10)\n- BBQ Chicken ($12)"

    elif "order" in text:
        return "Which pizza do you want?"

    elif "margherita" in text or "pepperoni" in text or "bbq" in text:
        st.session_state.order["pizza"] = text
        return "What size? (small / medium / large)"

    elif "small" in text or "medium" in text or "large" in text:
        st.session_state.order["size"] = text
        return "Enter your address"

    elif "address" in text or "street" in text:
        st.session_state.order["address"] = text
        return f"Order placed 🎉\n{st.session_state.order}"

    else:
        return "Type 'menu' or 'order'"

user_input = st.chat_input("Type here...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    reply = bot_reply(user_input)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)
