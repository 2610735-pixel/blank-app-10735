import streamlit as st

# 앱 제목 설정
st.title("🍿 영화관 세트 메뉴 조합기")
st.subheader("선택 가능한 모든 팝콘과 음료 조합을 확인해보세요!")

# 메뉴 옵션 정의
popcorn_options = ['기본', '카라멜', '어니언']
drink_options = ['생수', '탄산 음료']

# 구별을 위한 구분선
st.divider()

# 스트림릿 화면에 조합 출력하기
st.markdown("### 📋 추천 세트 메뉴 리스트")

# 반복문을 돌며 화면에 하나씩 출력
for popcorn in popcorn_options:
    for drink in drink_options:
        # st.write()를 사용하면 기존 print()처럼 화면에 텍스트가 출력됩니다.
        st.write(f"🎬 **세트메뉴:** {popcorn} 팝콘 + {drink}")
        