import streamlit as st

st.set_page_config(page_title="真實情境聽說訓練器", page_icon="🎧", layout="centered")
st.title("🎧 真實情境聽說訓練器")
st.caption("依照學習者程度與生活情境，設計可直接用於課堂的聽說任務。")

SCENARIOS = {
    "校園問路": {
        "goal": "詢問教室或校園設施的位置",
        "vocab": ["在哪裡", "旁邊", "左邊", "右邊", "一直走"],
        "model": "A：不好意思，圖書館在哪裡？\nB：一直走，在左邊。\nA：謝謝你！",
        "task": "學生 A 詢問兩個地點；學生 B 根據簡單校園地圖回答。"
    },
    "餐廳點餐": {
        "goal": "看菜單、詢問餐點並完成點餐",
        "vocab": ["請問", "一份", "不要", "多少錢", "謝謝"],
        "model": "A：請問，牛肉麵多少錢？\nB：一百二十元。\nA：我要一份，謝謝。",
        "task": "學生 A 點一道主餐和一杯飲料；學生 B 扮演店員並確認需求。"
    },
    "搭乘交通工具": {
        "goal": "詢問目的地、票價或搭乘方式",
        "vocab": ["到", "怎麼去", "車站", "下車", "票"],
        "model": "A：請問，這班車到車站嗎？\nB：會到，下一站下車。\nA：好的，謝謝。",
        "task": "學生 A 詢問如何到目的地；學生 B 提供簡短搭乘資訊。"
    },
    "購物": {
        "goal": "詢問商品價格、尺寸或數量",
        "vocab": ["這個", "那個", "多少錢", "太大", "小一點"],
        "model": "A：請問，這件多少錢？\nB：三百元。\nA：有小一點的嗎？",
        "task": "學生 A 詢問商品價格與尺寸；學生 B 回答並提供另一個選擇。"
    }
}
levels = {
    "初級 A1–A2": "使用短句、常見詞語；每次對話約 3–5 句。",
    "中級 B1–B2": "加入原因、比較或簡單追問；每次對話約 6–8 句。",
    "高級 C1": "加入委婉表達、語氣調整與臨場應對。"
}
with st.form("lesson_form"):
    scenario = st.selectbox("生活情境", list(SCENARIOS))
    level = st.selectbox("學習者程度", list(levels))
    focus = st.text_input("本次口說重點（選填）", placeholder="例如：詢問價格、確認方向")
    submitted = st.form_submit_button("產生聽說任務", type="primary")
if submitted:
    item = SCENARIOS[scenario]
    st.subheader("一、教學目標")
    st.write(item["goal"])
    st.caption(levels[level])
    st.subheader("二、核心詞語")
    st.write("、".join(item["vocab"]))
    st.subheader("三、示範對話")
    st.code(item["model"])
    st.subheader("四、資訊差口說任務")
    st.write(item["task"])
    if focus.strip():
        st.write("**加強重點：**", focus)
    st.subheader("五、教師觀察檢核")
    for criterion in ["能使用本課核心詞語", "能完成情境中的溝通目的", "能聽懂對方的主要訊息", "能適當回應或提出追問"]:
        st.checkbox(criterion, key=f"check_{criterion}")
    st.info("教學提醒：可先示範，再讓學生兩人一組交換角色練習。")
else:
    st.info("選擇情境與程度後，按下「產生聽說任務」即可建立教學草稿。")
