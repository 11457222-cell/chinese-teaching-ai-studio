import streamlit as st

st.set_page_config(page_title="漢字混淆診斷器", page_icon="字", layout="centered")
st.markdown(
    "[← 返回華語教學工具首頁](https://11457222-cell.github.io/chinese-teaching-ai-studio/)"
)
st.title("字 漢字混淆診斷器")
st.caption("整理易混淆漢字的差異，並建立辨識與應用練習。")

PRESETS = {
    "土／士": {
        "a": ("土", "土地、土豆", "上橫較短，下橫較長"),
        "b": ("士", "士兵、博士", "上橫較長，下橫較短"),
        "question": "「博士」的第一個字是哪一個？",
        "answer": "士",
        "why": "「博士」寫作「士」，上橫較長。"
    },
    "未／末": {
        "a": ("未", "未來、未完成", "上方兩橫距離較近，下面一橫較長"),
        "b": ("末", "週末、末尾", "上方一橫較長，位置較高"),
        "question": "「週＿」應該填哪個字？",
        "answer": "末",
        "why": "固定詞語是「週末」，表示一週的最後兩天。"
    },
    "日／目": {
        "a": ("日", "日期、生日", "內部通常一橫"),
        "b": ("目", "眼目、目標", "內部通常兩橫"),
        "question": "「目標」的第一個字是哪一個？",
        "answer": "目",
        "why": "「目標」的「目」內部有兩橫。"
    }
}
choice = st.selectbox("選擇一組常見易混淆字", list(PRESETS))
data = PRESETS[choice]
st.subheader("一、字形比較")
c1, c2 = st.columns(2)
with c1:
    st.markdown(f"# {data['a'][0]}")
    st.write("**常見詞語：**", data["a"][1])
    st.write("**辨識提示：**", data["a"][2])
with c2:
    st.markdown(f"# {data['b'][0]}")
    st.write("**常見詞語：**", data["b"][1])
    st.write("**辨識提示：**", data["b"][2])
st.divider()
st.subheader("二、理解檢查")
st.write(data["question"])
answer = st.radio("請選擇答案", [data["a"][0], data["b"][0]], horizontal=True)
if st.button("檢查答案", type="primary"):
    if answer == data["answer"]:
        st.success("答對了！" + data["why"])
    else:
        st.warning("再想一想。" + data["why"])
st.subheader("三、教師延伸活動")
st.write("1. 請學生各讀一次兩組詞語。")
st.write("2. 請學生觀察字形差異，並用其中一個詞語造句。")
st.write("3. 教師可請學生在課文中找出相同部件或相似字形。")
st.caption("本工具提供初步辨識練習；字形說明與詞語仍應依教材及字典核對。")
