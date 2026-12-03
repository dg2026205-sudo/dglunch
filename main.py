# -*- coding: utf-8 -*-
# 두근두근 급식실 - 스트림릿 앱 (실제 식판에 음식이 쌓이는 연출 버전)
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

# 6. 하트 몇 개마다 식판에 메뉴가 한 층 쌓일지 정해요. (숫자를 바꿔 보세요!)
STACK_UNIT = 5

# 식판에 눈에 보이게 쌓을 최대 층수 (너무 높아지면 화면이 길어져요)
MAX_VISIBLE_LAYERS = 8

# 7. 저장 공간 만들기
# session_state는 버튼을 눌러 화면이 새로고침되어도 값을 기억해 주는 저장소예요.
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menus}   # 메뉴별 하트 수
if "message" not in st.session_state:
    st.session_state["message"] = ""                           # 쌓였을 때 보여 줄 알림
if "balloons" not in st.session_state:
    st.session_state["balloons"] = False                       # 풍선 효과 여부
if "last_stacked" not in st.session_state:
    st.session_state["last_stacked"] = None                    # 방금 쌓인 (메뉴, 층) 기록


# 8. 그림을 안전하게 보여 주는 함수
# 그림을 불러오다 오류가 나도 앱 전체가 멈추지 않도록 try/except를 써요.
def show_image(menu_name, width):
    try:
        st.image(images[menu_name], width=width)
    except Exception:
        st.write("🖼️")   # 그림을 못 불러오면 대신 이모지를 보여 줘요.


# 9. 하트 버튼을 눌렀을 때 실행되는 함수
def add_heart(menu_name):
    # 해당 메뉴의 하트 수를 1 올려요.
    st.session_state["hearts"][menu_name] += 1
    new_count = st.session_state["hearts"][menu_name]

    # 하트 수가 STACK_UNIT의 배수가 되면 식판에 한 층 쌓였다는 알림을 준비해요.
    if new_count % STACK_UNIT == 0:
        layer = new_count // STACK_UNIT   # 몇 층째인지 (몫)
        st.session_state["message"] = f"🎉 {menu_name}이(가) 식판에 {layer}층째 쌓였어요!"
        st.session_state["balloons"] = True
        # 방금 쌓인 층을 기억해 두면, 그 층에만 '떨어지는' 애니메이션을 줄 수 있어요.
        st.session_state["last_stacked"] = (menu_name, layer)
    else:
        st.session_state["message"] = ""
        st.session_state["balloons"] = False
        st.session_state["last_stacked"] = None


# 10. 식판 HTML을 만들어 주는 함수
def build_tray_html():
    # (1) CSS 꾸미기 규칙: 식판 모양, 접시 모양 그림, 떨어지는 애니메이션
    css = """
<style>
.tray {
  background: linear-gradient(145deg, #cfd4da, #aeb5bd);
  border: 6px solid #8a929b;
  border-radius: 24px;
  padding: 18px;
  box-shadow: 0 8px 18px rgba(0,0,0,0.35), inset 0 2px 6px rgba(255,255,255,0.6);
  display: flex;
  flex-wrap: wrap;
  gap: 14px;
  justify-content: center;
  align-items: flex-end;
}
.slot {
  position: relative;
  width: 130px;
  background: #e9ecef;
  border-radius: 18px;
  box-shadow: inset 0 4px 10px rgba(0,0,0,0.3);
}
.food {
  position: absolute;
  width: 84px;
  height: 84px;
  border-radius: 50%;
  object-fit: cover;
  border: 3px solid #ffffff;
  box-shadow: 0 5px 8px rgba(0,0,0,0.4);
}
.drop { animation: drop 0.7s ease-out; }
@keyframes drop {
  0%   { transform: translateY(-160px) scale(1.3) rotate(0deg); opacity: 0; }
  70%  { opacity: 1; }
  100% { opacity: 1; }
}
.slot-label {
  position: absolute;
  bottom: 4px;
  width: 100%;
  text-align: center;
  font-size: 12px;
  color: #495057;
}
</style>
"""

    # (2) 층마다 조금씩 다르게 보이도록 좌우 위치와 기울기 값을 미리 정해 둬요.
    x_offsets = [0, 8, -8, 5, -5, 10, -10, 3]
    rotations = [0, 6, -6, 10, -10, 4, -4, 8]

    # (3) 층이 1 이상인 메뉴마다 칸(slot)을 하나씩 만들어요.
    slots_html = ""
    for menu in menus:
        layers = st.session_state["hearts"][menu] // STACK_UNIT
        if layers < 1:
            continue

        visible = min(layers, MAX_VISIBLE_LAYERS)
        layer_gap = 16                                  # 층 사이 간격(픽셀)
        slot_height = 84 + (visible - 1) * layer_gap + 40   # 칸 높이 계산

        imgs_html = ""
        for i in range(visible):
            # 아래층일수록 아래쪽에, 위층일수록 위쪽에 놓아요.
            bottom = 24 + i * layer_gap
            left = 23 + x_offsets[i % len(x_offsets)]
            rotate = rotations[i % len(rotations)]

            # 방금 쌓인 층이면 떨어지는 애니메이션 클래스를 붙여요.
            extra_class = ""
            if st.session_state["last_stacked"] == (menu, i + 1):
                extra_class = " drop"

            imgs_html += (
                f'<img class="food{extra_class}" src="{images[menu]}" '
                f'style="bottom:{bottom}px; left:{left}px; '
                f'transform: rotate({rotate}deg); z-index:{i + 1};">'
            )

        slots_html += (
            f'<div class="slot" style="height:{slot_height}px;">'
            f'{imgs_html}'
            f'<div class="slot-label">{menu} × {layers}층</div>'
            f'</div>'
        )

    return css + f'<div class="tray">{slots_html}</div>'


# 11. 쌓인 연출 알림 보여 주기 (버튼을 누른 직후에만 나타나요)
if st.session_state["message"]:
    st.success(st.session_state["message"])
if st.session_state["balloons"]:
    st.balloons()
    st.session_state["balloons"] = False   # 풍선은 한 번만 터뜨려요.

# 12. 메뉴를 한 줄씩 보여 주기 (투표 기능 + 메뉴 사진)
for menu in menus:
    # 화면을 세 칸으로 나눠요 (그림 / 메뉴 이름 / 하트 버튼)
    col_img, col_name, col_btn = st.columns([2, 3, 2])

    count = st.session_state["hearts"][menu]

    with col_img:
        # 메뉴 그림을 보여 줘요. (너비 100픽셀)
        show_image(menu, 100)

    with col_name:
        # 메뉴 이름을 글자로 보여 줘요.
        st.write(f"🍽️ {menu}")
        # 다음 층까지 남은 하트 수를 진행 막대와 글자로 보여 줘요.
        remain = STACK_UNIT - (count % STACK_UNIT)
        st.progress((count % STACK_UNIT) / STACK_UNIT)   # 0.0 ~ 1.0 사이 값
        st.caption(f"다음 층까지 하트 {remain}개")

    with col_btn:
        # 버튼에 현재 하트 수가 보이도록 라벨을 만들어요.
        st.button(
            f"❤️ {count}",
            key=f"heart_{menu}",      # 버튼마다 서로 다른 이름표(key)가 필요해요.
            on_click=add_heart,       # 버튼을 누르면 add_heart 함수 실행
            args=(menu,),             # 함수에 전달할 값(메뉴 이름)
        )

# 13. 식판 보여 주기
st.markdown("---")
st.subheader("🍱 우리 반 식판")

# 층이 1 이상인 메뉴가 하나라도 있는지 확인해요.
has_stack = any(st.session_state["hearts"][m] // STACK_UNIT >= 1 for m in menus)

if not has_stack:
    st.info(f"하트가 {STACK_UNIT}개 모이면 식판에 메뉴가 쌓여요. 하트를 눌러 보세요!")
else:
    # HTML을 화면에 그리려면 unsafe_allow_html=True가 필요해요.
    st.markdown(build_tray_html(), unsafe_allow_html=True)

# 14. 안내 문구
st.caption("마음에 드는 메뉴의 하트 버튼을 눌러 보세요!")
