import streamlit as st

from utils import generate_script

st.title("影片腳本生成器")

subject = st.text_input("請輸入影片主題")
video_length = st.number_input("請輸入影片的大致時長(單位: 分鐘)", min_value=0.1, step=0.1)
creativity = st.slider(
    "請輸入影片腳本的創造力(數字小說明更嚴謹，數字大說明更多樣化)",
    min_value=0.0,
    max_value=1.0,
    value=0.2,
    step=0.1
)

submit = st.button("生成腳本")

if submit and not subject:
    st.info("請輸入影片主題")
    st.stop()
if submit and not video_length >= 0.1:
    st.info("影片長度需要大於或等於0.1")
    st.stop()
if submit:
    with st.spinner("AI正在思考中, 請稍等..."):
        search_result, title, script = generate_script(subject, video_length, creativity)
    st.success("影片腳本已生成!")
    st.subheader("標題: ")
    st.write(title)
    st.subheader("影片腳本: ")
    st.write(script)
    with st.expander("維基百科搜尋結果"):
        st.info(search_result)