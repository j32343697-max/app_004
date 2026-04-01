import streamlit as st

# 페이지 설정
st.set_page_config(page_title="모임 회비 관리 계산기", layout="wide")

# CSS를 사용하여 Streamlit 기본 버튼을 주황색으로 변경
st.markdown("""
    <style>
    div.stButton > button:first-child {
        background-color: #ff6b00;
        color: white;
        border: none;
        padding: 10px 20px;
        font-size: 18px;
        font-weight: bold;
        width: 100%;
        border-radius: 8px;
    }
    div.stButton > button:hover {
        background-color: #e66000;
        color: white;
    }
    /* Clear 버튼 전용 스타일 */
    [data-testid="stBaseButton-secondary"] {
        background-color: #e9ecef !important;
        color: #333 !important;
    }
    </style>
""", unsafe_allow_html=True)

# 제목 및 설명
st.title("모임 회비 관리 계산기")
st.caption("총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.")

# 화면을 두 칸으로 나눔
col1, col2 = st.columns(2)

with col1:
    total_amount = st.number_input("총 금액 (원)", min_value=0, value=100000, step=1000)
    people_count = st.number_input("인원 수 (명)", min_value=1, value=4, step=1)
    tip_percent = st.slider("팁/서비스 비율 (%)", min_value=0, max_value=20, value=10)

# 결과값 계산
total_with_tip = total_amount * (1 + tip_percent / 100)
per_person = total_with_tip / people_count if people_count > 0 else 0

with col2:
    # 원본 박스 디자인 구현 (HTML/CSS)
    result_card = f"""
    <div style="background-color: #ffffff; padding: 20px; border: 1px solid #eee; border-radius: 8px; margin-top: 25px;">
        <p style="color: #888; font-size: 14px; margin-bottom: 5px;">1인당 금액 (원)</p>
        <div style="border: 1px solid #ddd; padding: 10px; border-radius: 4px; font-size: 18px; margin-bottom: 20px;">
            {int(per_person):,}
        </div>
        <p style="color: #888; font-size: 14px; margin-bottom: 5px;">팁 포함 총 금액 (원)</p>
        <div style="border: 1px solid #ddd; padding: 10px; border-radius: 4px; font-size: 18px;">
            {int(total_with_tip):,}
        </div>
    </div>
    """
    st.markdown(result_card, unsafe_allow_html=True)

# 하단 버튼 레이아웃
btn_col1, btn_col2 = st.columns(2)
with btn_col1:
    if st.button("Clear"):
        st.rerun()
with btn_col2:
    # Submit 버튼 (Streamlit은 값이 바뀔 때 자동 계산되지만, 디자인을 위해 배치)
    st.button("Submit")