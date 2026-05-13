import streamlit as st
import os
import random
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# --- 1. КОНФІГУРАЦІЯ ---
st.set_page_config(page_title="AI Brand Chameleon", layout="wide")
PROJECT_NAME = "AI Brand Chameleon"

st.markdown(f"""
    <style>
    /* Прибираємо відступи контейнера */
    .block-container {{
        padding-top: 1.5rem;
        padding-bottom: 0rem;
    }}
    /* Зменшуємо відстань між елементами (віджетами) */
    [data-testid="stVerticalBlock"] {{
        gap: 0.5rem;
    }}
    .stApp {{ background-color: #fcfaf8; }}
    h1, h2, h3 {{ 
        font-family: 'Playfair Display', serif; 
        color: #2c3e50;
        margin-bottom: 0.5rem;
    }}
    div.stButton > button:first-child {{
        background-color: #2c3e50; color: white; border-radius: 0px; font-weight: bold;
    }}
    </style>
    """, unsafe_allow_html=True)

# --- 2. ПІДКЛЮЧЕННЯ GROQ ---
api_key = os.getenv("GROQ_API_KEY")


def call_llama(system_prompt, user_prompt):
    if not api_key: return "Помилка: Ключ не знайдено."
    try:
        client = Groq(api_key=api_key)
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
        )
        return completion.choices[0].message.content
    except Exception as e:
        return f"Помилка ШІ: {str(e)}"


# --- 3. AI ЛОГІКА (Детектив та Бот) ---
def ai_detective_analysis(visitor):
    v_id = visitor.get('id', '')

    # Жорстка прив'язка до Tier на основі ID відвідувача
    if "premium_west" in v_id:
        return "Tier 1: Premium West"
    elif "functional_east" in v_id:
        return "Tier 2: Functional East"
    elif "emerging_asia" in v_id:
        return "Tier 3: Emerging Asia"

    return "Tier 2: Functional East"


def get_chameleon_bot_message(segment, product_name):
    # Ключі тепер мають точно збігатися з результатами ai_detective_analysis
    personas = {
        "Tier 1: Premium West": {
            "role": "Витончений консьєрж світового класу.",
            "style": "Звертання 'Вельмишановний гостю', пиши дуже інтелігентно, акцентуй на ексклюзивності, статусі та бездоганній якості."
        },
        "Tier 2: Functional East": {
            "role": "Прогресивний європейський дизайнер.",
            "style": "Пиши енергійно, використовуй емодзі, роби акцент на сучасному стилі, практичності та затишку вашої оселі."
        },
        "Tier 3: Emerging Asia": {
            "role": "Гід по естетиці дзен.",
            "style": "Пиши максимально лаконічно, спокійно. Акцентуй на гармонії простору, чистоті ліній та філософії менше — це більше."
        }
    }

    # Використовуємо Tier 2 як запасний варіант, якщо сегмент не знайдено
    config = personas.get(segment, personas["Tier 2: Functional East"])

    system_msg = f"Ти — {config['role']}. {config['style']} Мова: Українська."
    user_msg = f"Привітайся з клієнтом, який розглядає {product_name}. Напиши рівно 2-3 коротких речення."

    return call_llama(system_msg, user_msg)


# --- 4. ДАНІ ТА СТАН ---
catalog = {
    "Eames Lounge Chair": {
        "price": "145 000 грн",
        "images": {
            "Tier 1: Premium West": "assets/chair_west.jpg",
            "Tier 2: Functional East": "assets/chair_east.jpg",
            "Tier 3: Emerging Asia": "assets/chair_asia.jpg"
        },
        "ai_prompts": {
            "Tier 1: Premium West": "Luxurious penthouse, marble floors, golden hour sunlight, high-end art...",
            "Tier 2: Functional East": "Modern city apartment, brick wall, cozy textures, morning natural light...",
            "Tier 3: Emerging Asia": "Zen interior, tatami mats, paper sliding doors, delicate tree shadows..."
        }
    },
    "Noguchi Coffee Table": {
        "price": "65 000 грн",
        "images": {
            "Tier 1: Premium West": "assets/table_west.jpg",
            "Tier 2: Functional East": "assets/table_east.jpg",
            "Tier 3: Emerging Asia": "assets/table_asia.jpg"
        },
        "ai_prompts": {
            "Tier 1: Premium West": "Luxurious penthouse, marble floors, golden hour sunlight, high-end art...",
            "Tier 2: Functional East": "Modern city apartment, brick wall, cozy textures, morning natural light...",
            "Tier 3: Emerging Asia": "Zen interior, tatami mats, paper sliding doors, delicate tree shadows..."
        }
    }
}

simulated_visitors = [
    # --- ТIER 1: PREMIUM WEST (Західна Європа, США, ОАЕ) ---
    {
        "id": "premium_west_1",
        "name": "James (London, UK)",
        "location": "London, Mayfair",
        "device": "iPhone 15 Pro Max",
        "last_searched": "Bespoke tailoring, luxury real estate"
    },
    {
        "id": "premium_west_2",
        "name": "Maximilian (Monaco)",
        "location": "Monaco, Monte Carlo",
        "device": "iPad Pro",
        "last_searched": "Superyacht interiors, high-end watches"
    },
    {
        "id": "premium_west_3",
        "name": "Saeed (Dubai, UAE)",
        "location": "Dubai, Palm Jumeirah",
        "device": "iPhone 15 Pro",
        "last_searched": "Penthouse furniture, exclusive club membership"
    },

    # --- TIER 2: FUNCTIONAL EAST (Східна Європа, Центральна Європа) ---
    {
        "id": "functional_east_1",
        "name": "Олена (Kyiv, Ukraine)",
        "location": "Kyiv, Pechersk",
        "device": "MacBook Air",
        "last_searched": "Modern apartment design, ergonomic chairs"
    },
    {
        "id": "functional_east_2",
        "name": "Marek (Warsaw, Poland)",
        "location": "Warsaw, City Center",
        "device": "Windows Laptop",
        "last_searched": "Quality home office furniture, minimalist tech"
    },
    {
        "id": "functional_east_3",
        "name": "Klara (Prague, Czechia)",
        "location": "Prague, Vinohrady",
        "device": "iPhone 14",
        "last_searched": "Sustainable materials, comfortable living room"
    },

    # --- TIER 3: EMERGING ASIA (Японія, Китай, Східна Азія) ---
    {
        "id": "emerging_asia_1",
        "name": "Akira (Kyoto, Japan)",
        "location": "Kyoto, Nakagyo",
        "device": "Sony Xperia",
        "last_searched": "Zen garden, Wabi-sabi aesthetics, tea ceremony"
    },
    {
        "id": "emerging_asia_2",
        "name": "Wei (Hangzhou, China)",
        "location": "Hangzhou, West Lake",
        "device": "Xiaomi 14 Ultra",
        "last_searched": "Traditional Chinese minimalism, smart home art"
    },
    {
        "id": "emerging_asia_3",
        "name": "Hana (Seoul, South Korea)",
        "location": "Seoul, Gangnam",
        "device": "Samsung Galaxy S24",
        "last_searched": "Compact functional design, modern aesthetic"
    }
]

if 'user_segment' not in st.session_state:
    st.session_state.user_segment = "Tier 2: Functional East"
if 'current_product' not in st.session_state:
    st.session_state.current_product = "Eames Lounge Chair"

# --- 5. SIDEBAR ---
st.sidebar.title(f"🦎 {PROJECT_NAME}")

st.sidebar.subheader("📦 Select Product")
# Користувач обирає товар, і ми запам'ятовуємо його назву
selected_product_name = st.sidebar.selectbox("Product:", list(catalog.keys()))
st.session_state.current_product = selected_product_name

# Кнопка симуляції
if st.sidebar.button("🕵️ AI Detective: Simulate Visit", use_container_width=True):
    visitor = random.choice(simulated_visitors)
    st.session_state.visitor_data = visitor

    with st.sidebar.status("Analyzing footprint..."):
        # 1. Визначаємо сегмент через ШІ
        segment = ai_detective_analysis(visitor)
        st.session_state.user_segment = segment

        # 2. Беремо назву обраного товару для промпту
        product_name = st.session_state.current_product

        # 3. ГЕНЕРУЄМО ТЕКСТИ ОДИН РАЗ ТУТ І ЗБЕРІГАЄМО
        st.session_state.current_description = call_llama(
            # ЦЕЙ РЯДОК — System Prompt (Рольова інструкція):
            f"You are a professional copywriter specialized in {segment} market.",
            # ЦЕЙ РЯДОК — User Prompt (Завдання):
            f"Write a 3-sentence description of {product_name} specifically for a {segment} audience. "
            f"If it's Tier 1, focus on prestige. Tier 2 — on quality/comfort. Tier 3 — on harmony/design. "
            f"Language: Ukrainian."
        )
        # Генеруємо привітання бота. ПЕРЕДАЄМО ДВА АРГУМЕНТИ: сегмент та назву товару
        st.session_state.current_bot_msg = get_chameleon_bot_message(segment, product_name)
    # Після того, як все зберегли в session_state — перезавантажуємо сторінку
    st.rerun()

# st.sidebar.write("---")

# --- CHAMELEON BRAND VOICE (ЗІ СКРОЛОМ) ---
st.sidebar.subheader("💬 Brand Voice")
# Додаємо фіксовану висоту, щоб бот не "з'їдав" місце на панелі
with st.sidebar.container(height=180):
    if 'current_bot_msg' in st.session_state:
        # Використовуємо markdown замість chat_message, щоб текст завжди був угорі
        st.write(st.session_state.current_bot_msg)
    else:
        st.caption("Готовий до спілкування...")

# st.sidebar.write("---")

# --- СЕКЦІЯ DETECTED PROFILE (ЗАВЖДИ ВИДИМА) ---
st.sidebar.subheader("🕵️ Detected Profile")
st.sidebar.info(f"**Segment:** {st.session_state.user_segment}")

# Показуємо метадані (звідки запит), щоб журі бачило логіку
if 'visitor_data' in st.session_state:
    with st.sidebar.expander("📍 Visitor Metadata", expanded=True):
        v = st.session_state.visitor_data
        st.write(f"**Location:** {v['location']}")

# Чекбокс дебагу тепер НЕ буде змінювати текст, бо ми його не перегенеруємо
if st.sidebar.checkbox("Show AI Debug Info"):
    if 'visitor_data' in st.session_state:
        st.sidebar.write(st.session_state.visitor_data)

# --- 6. ОСНОВНИЙ ІНТЕРФЕЙС ---
st.title(f"🪑 {PROJECT_NAME} | Exclusive Collection")
st.markdown("---")

# Створюємо колонки
col1, col2 = st.columns([1.1, 1.3], gap="medium")
# Отримуємо дані вибраного товару
product_data = catalog[st.session_state.current_product]
current_segment = st.session_state.user_segment

with col1:
    images_map = product_data["images"]
    # Якщо сегмент не знайдено, беремо Tier 2 як базовий
    img_path = images_map.get(current_segment, images_map["Tier 2: Functional East"])
    st.image(img_path, use_container_width=True)

with col2:
    st.header(st.session_state.current_product)
    st.markdown(f"### {product_data['price']}")
    st.button("Add to Cart", width="stretch")

    st.markdown("---")

    st.subheader("📖 Product Description")
    # Висота контейнера 160-180px ідеальна для 3 речень без скролу
    with st.container(height=170):
        if 'current_description' in st.session_state:
            st.write(st.session_state.current_description)
        else:
            st.write("✨ Натисніть 'Simulate Visit'.")

    st.caption(f"✨ Experience customized for {current_segment}")