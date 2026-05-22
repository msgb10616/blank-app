import streamlit as st

# 웹 앱 제목 설정
st.title("🚚 배송비 안내 프로그램")
st.markdown("---")

# 1. 사용자 입력 받기
# 라디오 버튼을 이용해 정기 회원 여부 선택
member = st.radio("정기 회원입니까?", ("Yes (y)", "No (n)"))

# 숫자 입력창을 이용해 주문 금액 입력 받기 (기본값 0, 최소값 0)
total = st.number_input("주문 금액은 얼마입니까? (원)", min_value=0, value=0, step=1000)

st.markdown("---")

# 계산 및 결과 출력 버튼
if st.button("총 결제금액 계산하기"):
    # 정기 회원인 경우
    if member == "Yes (y)":
        st.info("💡 정기회원으로 배송비가 면제됩니다.")
    # 정기 회원이 아닌 경우
    else:
        st.warning("⚠️ 배송비 3천원이 부과됩니다.")
        total += 3000
    
    # 최종 금액 출력 (가독성을 위해 천 단위 콤마 추가)
    st.success(f"💰 총 결제금액은 **{total:,}원** 입니다.")