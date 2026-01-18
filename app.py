import streamlit as st
from brain import StickerLogic
import os

st.set_page_config(page_title="StickerMood", page_icon="🤣")

# ============================= UI =============================
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(-45deg, #FF512F, #DD2476, #240b36, #c31432);
        background-size: 400% 400%;
        animation: gradient 10s ease infinite;
    }
    @keyframes gradient { 0% { background-position: 0% 50%; } 50% { background-position: 100% 50%; } 100% { background-position: 0% 50%; } }
    
    .main-title { color: white; text-align: center; background: rgba(0,0,0,0.3); padding: 20px; border-radius: 30px; border: 3px dashed #FFEB3B; font-size: 40px; }
    
    /* فقاعات المحادثة */
    [data-testid="stChatMessage"]:nth-child(even) { background-color: rgba(255, 235, 59, 0.2) !important; flex-direction: row-reverse; }
    [data-testid="stChatMessage"]:nth-child(odd) { background-color: rgba(255, 255, 255, 0.2) !important; }
    </style>
    """, unsafe_allow_html=True)

st.markdown('<h1 class="main-title">🎬 ستيكر المود: قصف جبهات 🤡</h1>', unsafe_allow_html=True)

if "logic" not in st.session_state:
    st.session_state.logic = StickerLogic()
    st.session_state.chat_history = []
    st.session_state.used_stickers = {"متحمس": [], "حزين": [], "غاضب": [], "ساخر": []}

# ======================== show the chat ============================
for i, chat in enumerate(st.session_state.chat_history):
    with st.chat_message(chat["role"]):
        st.write(chat["content"])
        if "sticker" in chat and chat["sticker"]:
            st.image(chat["sticker"], width=300)
            with open(chat["sticker"], "rb") as file:
                st.download_button(
                    label="📥 تحميل الستيكر",
                    data=file,
                    file_name=os.path.basename(chat["sticker"]),
                    mime="image/jpeg",
                    key=f"btn_{i}"
                )
# ============================ input ==============================
if prompt := st.chat_input("شن مودك"):
    st.session_state.chat_history.append({"role": "user", "content": prompt})
    
    mood, path, updated_list = st.session_state.logic.get_mood_sticker(prompt, st.session_state.used_stickers)
    
    if mood:
        st.session_state.used_stickers[mood] = updated_list
        res_text = f"مودك الآن {mood}:"
        st.session_state.chat_history.append({"role": "assistant", "content": res_text, "sticker": path})
        
        if mood == "متحمس": st.balloons()
        elif mood == "حزين": st.snow()
        
    st.rerun()