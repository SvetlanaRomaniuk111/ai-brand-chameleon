import streamlit as st
import random
import os
from dotenv import load_dotenv
from groq import Groq

# --- 1. КОНФІГУРАЦІЯ ---
st.set_page_config(
    page_title="AI Brand Chameleon", layout="wide", initial_sidebar_state="expanded"
)
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
PROJECT_NAME = "AI Brand Chameleon"

# --- 2. МУЛЬТИМОВНИЙ СЛОВНИК ІНТЕРФЕЙСУ ---
LANG_PACK = {
    "UA": {
        "store_title": "Розумний магазин",
        "select_product": "Оберіть модель:",
        "choose_title": "🛒 Вибір товару",
        "price": "Ціна:",
        "add_to_cart": "Додати у кошик",
        "ai_consultant": "💬 ШІ-Консультант",
        "waiting_sim": "🤖 Очікує початку симуляції візиту...",
        "product_desc": "📖 Опис продукту",
        "hint_text": "✨ Натисніть **'Зімітувати візит клієнта'** зліва, щоб побачити, як продукт виглядатиме в інтер'єрі.",
        "sidebar_panel": "🕵️ Панель ШІ-Детектива",
        "sidebar_caption": "Ця панель створена для демонстрації роботи алгоритму журі хакатону.",
        "sim_button": "Зімітувати візит клієнта",
        "analyzing": "Аналіз цифрового сліду...",
        "visitor": "Покупець:",
        "location": "Походження:",
        "interest": "Інтерес:",
        "detected_style": "Обраний стиль для сайту:",
        "mode_caption": "Поточний режим відображення:",
        "products": {"Chair": "Дизайнерське крісло", "Table": "Мінімалістичний стіл"},
        "interests": ["Дзен-дизайн", "Функціональність", "Люксовий лофт"],
        "countries": ["Токіо, Японія", "Берлін, Німеччина", "Мілан, Італія"],
    },
    "EN": {
        "store_title": "Smart Store",
        "select_product": "Select model:",
        "choose_title": "🛒 Choose Item",
        "price": "Price:",
        "add_to_cart": "Add to Cart",
        "ai_consultant": "💬 AI Assistant",
        "waiting_sim": "🤖 Waiting for simulation to start...",
        "product_desc": "📖 Product Description",
        "hint_text": "✨ Click **'Simulate AI Visit'** on the left to see how the product looks inside the interior.",
        "sidebar_panel": "🕵️ AI Detective Panel",
        "sidebar_caption": "This panel is designed to demonstrate the algorithm to the hackathon jury.",
        "sim_button": "Simulate AI Visit",
        "analyzing": "Analyzing digital footprint...",
        "visitor": "Visitor:",
        "location": "Location:",
        "interest": "Interest:",
        "detected_style": "Selected style for site:",
        "mode_caption": "Current display mode:",
        "products": {"Chair": "Designer Chair", "Table": "Minimalist Table"},
        "interests": ["Zen design", "Functionality", "Luxury loft"],
        "countries": ["Tokyo, Japan", "Berlin, Germany", "Milan, Italy"],
    },
}

# --- 3. КАТАЛОГ ТОВАРІВ ---
catalog = {
    "Chair": {
        "price": "$650",
        "images": {
            "Default": "assets/chair_white.jpg",
            "West": "assets/chair_west.jpg",
            "East": "assets/chair_east.jpg",
            "Asia": "assets/chair_asia.jpg",
        },
    },
    "Table": {
        "price": "$350",
        "images": {
            "Default": "assets/table_white.jpg",
            "West": "assets/table_west.jpg",
            "East": "assets/table_east.jpg",
            "Asia": "assets/table_asia.jpg",
        },
    },
}


# --- 4. ФУНКЦІЇ AI ---
def call_llama(system_prompt, user_prompt):
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            model="llama-3.3-70b-versatile",
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"AI Error: {e}"


# --- 5. SESSION STATE ---
if "lang" not in st.session_state:
    st.session_state.lang = "UA"
if "image_mode" not in st.session_state:
    st.session_state.image_mode = "Default"
if "user_segment_display" not in st.session_state:
    st.session_state.user_segment_display = "Default"
if "visitor_data" not in st.session_state:
    st.session_state.visitor_data = None

T = LANG_PACK[st.session_state.lang]

# --- 6. ПІДГОТОВКА СТРУКТУРИ ЕКРАНУ (Критично для черговості Python!) ---
# Спочатку малюємо верхній заголовок сайту
st.title(f"🏠 {PROJECT_NAME} | {T['store_title']}")

# Створюємо колонки головного інтерфейсу
col1, col2 = st.columns([1.1, 1.3], gap="medium")

with col1:
    st.subheader(T["choose_title"])
    # СУПЕР-ХАК: Оголошуємо селектбокс тут, на самому початку виконання коду сторінки!
    # Тепер він виконається РАНІШЕ, ніж код бокової панелі з кнопкою симуляції
    current_key = st.selectbox(
        T["select_product"],
        options=list(catalog.keys()),
        format_func=lambda x: LANG_PACK[st.session_state.lang]["products"][x],
        key="selected_item",
        label_visibility="collapsed",
    )

# --- 7. СКИДАННЯ СТАНУ ПРИ ЗМІНІ ТОВАРУ ---
if "previous_product" not in st.session_state:
    st.session_state.previous_product = current_key

if st.session_state.previous_product != current_key:
    st.session_state.previous_product = current_key
    st.session_state.image_mode = "Default"
    st.session_state.user_segment_display = "Default"
    st.session_state.visitor_data = None
    if "current_description" in st.session_state:
        del st.session_state.current_description
    if "current_bot_msg" in st.session_state:
        del st.session_state.current_bot_msg
    st.rerun()

# --- 8. SIDEBAR (Тепер він 100% бачить правильний current_key розгорнутого коду!) ---
with st.sidebar:
    selected_lang = st.radio(
        "🌐 Language / Мова",
        options=["UA", "EN"],
        index=0 if st.session_state.lang == "UA" else 1,
        horizontal=True,
    )

    if selected_lang != st.session_state.lang:
        st.session_state.lang = selected_lang
        st.session_state.image_mode = "Default"
        st.session_state.user_segment_display = "Default"
        st.session_state.visitor_data = None
        if "current_description" in st.session_state:
            del st.session_state.current_description
        if "current_bot_msg" in st.session_state:
            del st.session_state.current_bot_msg
        st.rerun()

    st.title(f"🦎 {PROJECT_NAME}")
    st.write("---")
    st.subheader(T["sidebar_panel"])
    st.caption(T["sidebar_caption"])

    if st.button(T["sim_button"], use_container_width=True, type="primary"):
        idx = random.randint(0, 2)
        visitor = {
            "name": ["Yuki", "Alex", "Elena"][idx],
            "loc_raw": ["Tokyo", "Berlin", "Milan"][idx],
            "loc": T["countries"][idx],
            "interest": T["interests"][idx],
        }
        st.session_state.visitor_data = visitor

        with st.status(T["analyzing"]):
            if "Tokyo" in visitor["loc_raw"]:
                img_key = "Asia"
                seg_text = "Tier 3: Emerging Asia"
            elif "Berlin" in visitor["loc_raw"]:
                img_key = "East"
                seg_text = "Tier 2: Functional East"
            else:
                img_key = "West"
                seg_text = "Tier 1: Premium West"

            st.session_state.image_mode = img_key
            st.session_state.user_segment_display = seg_text

            # ШІ гарантовано бере Стіл, бо селектбокс відпрацював вище за кнопку!
            prod_name_for_ai = T["products"][current_key]

            ai_lang_instruction = (
                "Ukrainian language кирилицею"
                if st.session_state.lang == "UA"
                else "English language"
            )

            st.session_state.current_description = call_llama(
                f"You are an expert copywriter fluent in {ai_lang_instruction}.",
                f"Write exactly 2 sentences describing the benefits of {prod_name_for_ai} for a customer who loves {seg_text} style. Write strictly in {ai_lang_instruction}. No characters from other languages.",
            )

            st.session_state.current_bot_msg = call_llama(
                f"You are a polite store assistant speaking {ai_lang_instruction}.",
                f"Write exactly 1 short welcoming sentence for a customer looking at {prod_name_for_ai} in {seg_text} style. Language: {ai_lang_instruction}.",
            )
        st.rerun()

    if st.session_state.visitor_data:
        v = st.session_state.visitor_data
        st.info(
            f"**{T['visitor']}** {v['name']}\n\n**{T['location']}** {v['loc']}\n\n**{T['interest']}** {v['interest']}"
        )
        st.success(
            f"**{T['detected_style']}**\n{st.session_state.user_segment_display}"
        )

# --- 9. ВІДОБРАЖЕННЯ ГРАФІКИ ТА ПРАВОЇ КОЛОНКИ ---
with col1:
    # Малюємо картинку (вона стоїть під селектбоксом, який ми оголосили в секції 6)
    product_data = catalog[current_key]
    img_path = product_data["images"].get(
        st.session_state.image_mode, product_data["images"]["Default"]
    )
    st.image(img_path, use_container_width=True)

with col2:
    display_name = T["products"][current_key]
    st.header(display_name)
    st.markdown(f"### {T['price']} {product_data['price']}")
    st.button(T["add_to_cart"], use_container_width=True)

    # BRAND VOICE
    st.subheader(T["ai_consultant"])
    if (
        "current_bot_msg" in st.session_state
        and st.session_state.image_mode != "Default"
    ):
        st.chat_message("assistant").write(st.session_state.current_bot_msg)
    else:
        st.caption(T["waiting_sim"])

    st.subheader(T["product_desc"])
    if (
        "current_description" in st.session_state
        and st.session_state.image_mode != "Default"
    ):
        st.write(st.session_state.current_description)
    else:
        st.info(T["hint_text"])

st.caption(f"{T['mode_caption']} {st.session_state.user_segment_display}")
