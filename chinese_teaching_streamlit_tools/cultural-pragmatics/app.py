import streamlit as st

st.set_page_config(page_title="文化語用情境設計器", page_icon="💬", layout="centered")
st.title("💬 文化語用情境設計器")
st.caption("從人際關係與溝通目的出發，設計華語語用教學活動。")

situations = {
    "向老師請求延後交作業": {
        "goal": "提出請求並簡單說明原因",
        "direct": "老師，我晚一點交作業。",
        "polite": "老師，不好意思，我可以明天再交作業嗎？因為我還需要一點時間。"
    },
    "拒絕朋友的邀約": {
        "goal": "婉轉拒絕並維持友好關係",
        "direct": "我不去。",
        "polite": "謝謝你邀請我！可是我那天有事，這次可能沒辦法去。"
    },
    "向店員反映商品問題": {
        "goal": "說明問題並提出合理請求",
        "direct": "這個壞了，換一個。",
        "polite": "不好意思，我買的商品好像有問題，可以請你幫我確認一下嗎？"
    },
    "第一次拜訪朋友的家": {
        "goal": "使用合宜的問候與感謝表達",
        "direct": "我來了。",
        "polite": "你好，打擾了。謝謝你邀請我來家裡。"
    }
}
with st.form("pragmatics"):
    situation = st.selectbox("溝通情境", list(situations))
    relationship = st.selectbox("雙方關係", ["學生與老師", "朋友", "顧客與店員", "初次見面"])
    level = st.selectbox("學習者程度", ["初級 A1–A2", "中級 B1–B2", "高級 C1"])
    culture_note = st.text_input("想比較的文化或語言背景（選填）", placeholder="例如：學習者熟悉的語言文化")
    go = st.form_submit_button("產生語用教學設計", type="primary")
if go:
    item = situations[situation]
    st.subheader("一、溝通目標")
    st.write(item["goal"])
    st.write(f"**情境：** {situation}　｜　**關係：** {relationship}　｜　**程度：** {level}")
    st.subheader("二、表達方式比較")
    st.write("**較直接的說法**")
    st.info(item["direct"])
    st.write("**較委婉的說法**")
    st.success(item["polite"])
    st.subheader("三、語用觀察")
    st.write("請學生觀察：稱呼、禮貌用語、請求方式、原因說明，以及語氣是否符合雙方關係。")
    if culture_note.strip():
        st.write("**跨文化討論方向：**", f"請比較上述表達與「{culture_note}」中的常見表達，避免將單一例子概括成所有人的習慣。")
    st.subheader("四、課堂角色扮演")
    st.write("兩人一組，一人提出需求，另一人回應；交換角色後，討論哪種說法較符合情境，以及原因。")
    st.subheader("五、教師檢核")
    for item_text in ["表達清楚傳達溝通目的", "用語符合人際關係", "能使用適當的禮貌策略", "能說明不同說法帶來的語氣差異"]:
        st.checkbox(item_text, key=f"rubric_{item_text}")
else:
    st.info("選擇一個情境與學習者程度，即可產生語用教學活動草稿。")
st.caption("文化表達會因個人、地區與情境而異；請將比較結果視為討論起點，不要把單一說法當成所有人的固定規則。")
