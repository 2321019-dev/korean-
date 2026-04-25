
import streamlit as st
import re

def simple_korean_correct(text):
    text = re.sub(r'\s+', ' ', text)

    rules = {
        "밥을먹엇다": "밥을 먹었다",
        "학교에갓다": "학교에 갔다",
        "먹엇다": "먹었다",
        "갓다": "갔다"
    }

    for wrong, right in rules.items():
        text = text.replace(wrong, right)

    return text


st.title("🇰🇷 한국어 맞춤법 & 띄어쓰기 교정기")

st.write("간단한 오타 및 띄어쓰기 수정 앱입니다.")

text = st.text_area("문장을 입력하세요")

if st.button("교정하기"):
    if text.strip() == "":
        st.warning("문장을 입력해주세요!")
    else:
        result = simple_korean_correct(text)

        st.subheader("수정 전")
        st.write(text)

        st.subheader("수정 후")
        st.success(result)
