import streamlit as st
import random

# 페이지 제목 및 아이콘 설정
st.set_page_config(page_title="오늘의 추천 메뉴 봇", page_icon="🍱")

# 메뉴 데이터
weather_menu = {
    "맑음 ☀️": {
        "ment": "날씨가 화창해서 기분까지 상쾌하네요! 산뜻하거나 깔끔한 음식을 추천합니다.",
        "foods": ["초밥/스시", "연어 포케", "냉면/밀면", "까르보나라 파스타", "수제 버거", "돈가스 정식", "제육볶음"]
    },
    "비/흐림 🌧️": {
        "ment": "우중충하고 쌀쌀한 날씨엔 따끈한 국물이나 기름진 음식을 추천합니다.",
        "foods": ["부대찌개", "얼큰한 짬뽕", "바지락 칼국수", "감자탕", "마라탕", "떡볶이와 튀김", "김치찌개"]
    },
    "더움 🔥": {
        "ment": "에어컨 밑에서 먹는 시원한 음식이나, 기력을 보충할 보양식을 추천합니다.",
        "foods": ["살얼음 동동 물냉면", "냉소바", "삼계탕", "비빔국수", "장어덮밥", "샌드위치"]
    },
    "추움 ❄️": {
        "ment": "찬 바람에 온몸이 으슬으슬할 땐 뜨끈한 뚝배기 요리로 몸을 녹여보세요.",
        "foods": ["순대국밥/돼지국밥", "샤브샤브", "우동", "갈비탕", "뚝배기 불고기", "설렁탕", "돈코츠 라멘"]
    }
}

# 웹 화면 구성
st.title("🤖 오늘의 추천 메뉴 봇")
st.write("안녕하세요! 오늘 여러분 동네의 날씨에 맞춰 맛있는 메뉴를 골라드릴게요.")
st.markdown("---")

# 날씨 선택 (라디오 버튼)
weather_list = list(weather_menu.keys())
selected_weather = st.radio("📍 오늘 날씨는 어떤가요?", weather_list, index=0)

st.markdown("---")

# 추천 버튼
if st.button("🍱 맛있는 메뉴 추천받기", type="primary"):
    weather_info = weather_menu[selected_weather]
    
    # 3개 메뉴 무작위 추출
    recommended_foods = random.sample(weather_info["foods"], 3)
    
    # 결과 출력
    st.subheader(f"📍 오늘 날씨: {selected_weather}")
    st.info(f"💬 봇의 한마디: {weather_info['ment']}")
    
    st.write("### 🔥 인공지능 추천 후보 TOP 3")
    for i, food in enumerate(recommended_foods, 1):
        st.markdown(f"### **{i}순위. {food}**")
        
    st.success("오늘도 든든하고 맛있는 식사 하세요! 😋")
