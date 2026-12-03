# -*- coding: utf-8 -*-
# 두근두근 급식실 - 스트림릿 앱 (메뉴 그림 추가 버전)
# 실행 방법(내 컴퓨터): streamlit run main.py

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# 2. 앱 제목
st.title("두근두근 급식실")

# 3. 날짜와 급식 시간 안내
st.subheader("12월 3일(목) 점심 메뉴")

# 4. 메뉴 목록 (리스트)
menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치",
]

# 5. 메뉴별 그림 주소 (딕셔너리: '메뉴 이름' -> '그림 주소')
images = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
}

# 6. 하트 수를 저장할 공간 만들기
# session_state는 버튼을 눌러 화면이 새로고침되어도 값을 기억해 주는 저장소예요.
# 처음 실행할 때만 모든 메뉴의 하트 수를 0으로 만들어 줘요.
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menus}


# 7. 하트 버튼을 눌렀을 때 실행되는 함수
def add_heart(menu_name):
    # 해당 메뉴의 하트 수를 1 올려요.
    st.session_state["hearts"][menu_name] += 1


# 8. 메뉴를 한 줄씩 보여 주기
for menu in menus:
    # 화면을 세 칸으로 나눠요 (그림 / 메뉴 이름 / 하트 버튼)
    col_img, col_name, col_btn = st.columns([2, 3, 2])

    with col_img:
        # 메뉴 그림을 보여 줘요. (칸 너비에 맞춰 크기가 조절돼요)
        st.image(images[menu], use_container_width=True)

    with col_name:
        # 메뉴 이름을 글자로 보여 줘요.
        st.write(f"🍽️ {menu}")

    with col_btn:
        # 버튼에 현재 하트 수가 보이도록 라벨을 만들어요.
        count = st.session_state["hearts"][menu]
        st.button(
            f"❤️ {count}",
            key=f"heart_{menu}",      # 버튼마다 서로 다른 이름표(key)가 필요해요.
            on_click=add_heart,       # 버튼을 누르면 add_heart 함수 실행
            args=(menu,),             # 함수에 전달할 값(메뉴 이름)
        )

# 9. 안내 문구
st.caption("마음에 드는 메뉴의 하트 버튼을 눌러 보세요!")
