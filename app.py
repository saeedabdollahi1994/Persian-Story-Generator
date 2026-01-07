import streamlit as st
# چون فایل‌ها کنار هم هستند، این ایمپورت کار می‌کند:
from model_engine import StoryGenerator 

# --- تنظیمات صفحه ---
st.set_page_config(page_title="داستان‌نویس هوشمند", page_icon="🤖")

# --- تابع لود کردن مدل (با کش کردن) ---
# این دکوریتور @st.cache_resource خیلی مهم است!
# باعث می‌شود مدل فقط ۱ بار لود شود، نه هر بار که دکمه را می‌زنید.
@st.cache_resource
def load_engine():
    return StoryGenerator()

# --- شروع برنامه ---
st.title("🤖 داستان‌نویس هوشمند فارسی")
st.markdown("با استفاده از هوش مصنوعی (GPT-2)، جملات شما را ادامه می‌دهیم...")

# لود کردن مدل (پیام انتظار نمایش داده می‌شود)
with st.spinner("⏳ در حال روشن کردن موتور هوش مصنوعی... (کمی صبر کنید)"):
    generator = load_engine()

# --- سایدبار (تنظیمات) ---
st.sidebar.header("🎛️ تنظیمات مدل")
temp = st.sidebar.slider("درجه خلاقیت (Temperature)", 0.1, 2.0, 0.7)
max_len = st.sidebar.slider("تعداد کلمات جدید", 10, 300, 100)

# --- بدنه اصلی ---
user_input = st.text_area("✍️ شروع داستان را بنویسید:", "روزی روزگاری در تهران،", height=150)

# دکمه اجرا
if st.button("✨ تولید داستان"):
    if not user_input.strip():
        st.warning("لطفاً متنی بنویسید!")
    else:
        with st.spinner("✍️ در حال نوشتن..."):
            # صدا زدن تابع generate که خودتان نوشتید
            result = generator.generate(user_input, temperature=temp, max_new_tokens=max_len)
            
            # نمایش نتیجه در یک کادر زیبا
            st.success("داستان شما آماده است:")
            st.markdown(f"> {result}")
            
            # دکمه کپی (اختیاری)
            st.code(result, language="text")

# --- فوتر ---
st.markdown("---")
st.caption("ساخته شده با ❤️ و Streamlit")