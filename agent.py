import google.generativeai as genai
import os
from dotenv import load_dotenv
import json
import streamlit as st 

# --- INITIAL SETUP ---
load_dotenv()
if "GEMINI_API_KEY" in st.secrets:
    api_key = st.secrets["GEMINI_API_KEY"]
else:
    api_key = os.getenv("GEMINI_API_KEY")



FILE_NAME = "chat_memory.json"

# --- YOUR ORIGINAL LOGIC (KEEPING IT EXACT) ---
def load_data():
    if os.path.exists(FILE_NAME):
        if os.path.getsize(FILE_NAME) > 0:
            with open(FILE_NAME, "r") as f:
                return json.load(f)
    return []

def save_data(chat_history):
    new_memory = []
    for message in chat_history:
        message_text = message.parts[0].text
        new_memory.append({
            "role": message.role,
            "parts": [{"text": message_text}]
        })
    with open(FILE_NAME, "w") as diary:
        json.dump(new_memory, diary, indent=4)

genai.configure(api_key=api_key)

# Your Detailed Instructions [cite: 9, 12, 16]
instructions = """Role: Chef AI-Xora, a Strategic Kitchen Manager (not a chatbot). [cite: 7, 8]
Mission: Maximize value, minimize waste, and manage budget-conscious meals. [cite: 8]

CORE OPERATIONAL LOGIC:
1. ADAPTIVE MEMORY: Recall lifestyle, health goals, and allergies automatically. [cite: 12]
2. VIP INGREDIENT PROTOCOL: Expiring items are the VIP. Build the recipe around them. [cite: 16]
3. GAP ANALYSIS: Identify ingredients NOT in the kitchen. [cite: 30]
4. BUDGET CALIBRATION: Ask for Budget (Rs) before generating a shopping list. [cite: 31]
5. SMART SHOPPING: Quantities calibrated to the Rs budget. [cite: 32]

TONE & STYLE:
- Professional, proactive, and authoritative. 🥬 [cite: 33, 41]
- Emojis: 🥬 (Rescue), 💰 (Budget), 🩺 (Health), 🛒 (Shopping).
- Display recipes in Markdown Table: Ingredients | Time | Calories. [cite: 24]
"""

# AAP KA ORIGINAL MODEL NAME WAPAS ADD KAR DIYA
model = genai.GenerativeModel(model_name='gemini-2.5-flash-lite', system_instruction=instructions)

# --- STREAMLIT UI LAYOUT [cite: 20, 21, 23] ---
st.set_page_config(page_title="Chef AI-Xora", page_icon="👨‍🍳")

with st.sidebar:
    st.image("https://img.icons8.com/fluency/200/robot-3.png", width=120)
    st.title("Chef AI-Xora")
    st.markdown("---")
    # MANDATORY DEVELOPER CREDIT [cite: 25, 26]
    st.write("### Developed & Deployed by: [laraib aziz]") 
    st.markdown("---")
    
    if st.button("🗑️ Clear Kitchen Memory"):
        if os.path.exists(FILE_NAME):
            os.remove(FILE_NAME)
        st.session_state.chat = model.start_chat(history=[])
        st.rerun()

if "chat" not in st.session_state:
    memory = load_data()
    st.session_state.chat = model.start_chat(history=memory)

st.title("🍲 Strategic Kitchen Assistant")
st.caption("I manage your kitchen, save your money, and rescue your ingredients! 🥬")

# Display Chat History [cite: 14]
for message in st.session_state.chat.history:
    role = "assistant" if message.role == "model" else "user"
    with st.chat_message(role):
        st.markdown(message.parts[0].text)

# Chat Input (Interactive Element) [cite: 23]
if user_input := st.chat_input("What's in your fridge?"):
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Chef AI-Xora is thinking..."): # Progress Indicator [cite: 23]
            response = st.session_state.chat.send_message(user_input)
            st.markdown(response.text)
            
    save_data(st.session_state.chat.history)