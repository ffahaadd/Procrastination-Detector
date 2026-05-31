# procrastination_agent/webapp.py
# PROCRASTINATION DETECTOR - WHATSAPP STYLE EDITION

import streamlit as st
import pandas as pd
import plotly.express as px
import random
import time

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="Procrastination Detector",
    page_icon="🧠",
    layout="wide"
)

# ==========================================
# SUNSET GLASSMORPHISM THEME
# ==========================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800&display=swap');

    /* Rich Sunset Background */
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #1a1a4e 30%, #24243e 60%, #0f0c29 100%);
        font-family: 'Poppins', sans-serif;
    }

    /* Animated background blobs */
    .stApp::before {
        content: '';
        position: fixed;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background:
            radial-gradient(circle at 20% 30%, rgba(255, 94, 58, 0.12) 0%, transparent 40%),
            radial-gradient(circle at 80% 70%, rgba(255, 200, 0, 0.1) 0%, transparent 40%),
            radial-gradient(circle at 60% 20%, rgba(255, 0, 128, 0.08) 0%, transparent 35%),
            radial-gradient(circle at 10% 80%, rgba(0, 200, 255, 0.08) 0%, transparent 35%);
        pointer-events: none;
        z-index: 0;
    }

    /* Glassmorphism Cards */
    .custom-card {
        background: rgba(255, 255, 255, 0.07);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border-radius: 16px;
        padding: 20px;
        margin: 8px 0;
        border: 1px solid rgba(255, 255, 255, 0.15);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        font-family: 'Poppins', sans-serif;
        color: #ffffff !important;
        transition: transform 0.2s, box-shadow 0.2s;
    }

    .custom-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 12px 40px rgba(255, 94, 58, 0.2);
    }

    .custom-card h3 {
        color: rgba(255,255,255,0.7) !important;
        font-size: 0.95rem;
        font-weight: 600;
        margin-bottom: 8px;
    }

    .custom-card h2 {
        font-size: 2rem;
        font-weight: 800;
        margin: 0;
    }

    /* Sidebar Glass */
    [data-testid="stSidebar"] {
        background: rgba(15, 12, 41, 0.85) !important;
        backdrop-filter: blur(20px);
        border-right: 1px solid rgba(255, 94, 58, 0.3) !important;
        box-shadow: 4px 0 30px rgba(255, 94, 58, 0.1);
    }

    [data-testid="stSidebar"] * {
        color: #f0e6ff !important;
    }

    /* Gradient Buttons */
    .stButton button {
        background: linear-gradient(135deg, #ff5e3a, #ff9a00) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px;
        font-weight: 700;
        font-family: 'Poppins', sans-serif;
        letter-spacing: 0.5px;
        transition: all 0.25s ease;
        box-shadow: 0 4px 20px rgba(255, 94, 58, 0.4);
        padding: 8px 20px;
    }
    .stButton button:hover {
        background: linear-gradient(135deg, #ff9a00, #ff5e3a) !important;
        box-shadow: 0 6px 28px rgba(255, 154, 0, 0.6);
        transform: translateY(-2px) scale(1.02);
    }

    /* Main Title */
    .main-title {
        text-align: center;
        background: linear-gradient(135deg, #ff5e3a, #ff9a00, #ffcc00);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 2.8rem;
        font-weight: 800;
        font-family: 'Poppins', sans-serif;
        letter-spacing: 2px;
        filter: drop-shadow(0 0 20px rgba(255, 94, 58, 0.5));
    }

    /* Greeting Box */
    .greeting-box {
        background: rgba(255, 255, 255, 0.07);
        backdrop-filter: blur(10px);
        border-radius: 16px;
        padding: 18px;
        margin: 12px 0;
        text-align: center;
        font-size: 1.1rem;
        font-weight: 600;
        color: #ffd6c0;
        border: 1px solid rgba(255, 94, 58, 0.4);
        box-shadow: 0 4px 20px rgba(255, 94, 58, 0.15);
    }

    /* Text colors */
    .stMarkdown, .stText, p, h1, h2, h3, label {
        color: #f0e6ff !important;
        font-family: 'Poppins', sans-serif !important;
    }

    /* Divider */
    hr {
        border: none !important;
        height: 1px !important;
        background: linear-gradient(90deg, transparent, rgba(255,94,58,0.5), transparent) !important;
        margin: 20px 0 !important;
    }

    /* Dataframe */
    .stDataFrame {
        border-radius: 12px;
        border: 1px solid rgba(255,255,255,0.1) !important;
        overflow: hidden;
        background: rgba(255,255,255,0.05);
    }

    /* Input fields */
    .stTextInput input {
        background: rgba(255,255,255,0.08) !important;
        border: 1px solid rgba(255, 94, 58, 0.4) !important;
        color: #ffffff !important;
        border-radius: 10px;
        font-family: 'Poppins', sans-serif !important;
    }
    .stTextInput input:focus {
        border-color: #ff9a00 !important;
        box-shadow: 0 0 0 2px rgba(255, 154, 0, 0.2) !important;
    }

    /* Checkbox */
    .stCheckbox label {
        color: #f0e6ff !important;
    }

    /* Scrollbar */
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: #0f0c29; }
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(#ff5e3a, #ff9a00);
        border-radius: 3px;
    }

    /* Caption */
    .stCaptionContainer, small {
        color: rgba(240, 230, 255, 0.6) !important;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# TITLE
# ==========================================
st.markdown('<p class="main-title">🔥 PROCRASTINATION DETECTOR 🔥</p>', unsafe_allow_html=True)
st.markdown("---")

# ==========================================
# USER NAME INPUT
# ==========================================
if "user_name" not in st.session_state:
    st.session_state.user_name = None

if st.session_state.user_name is None:
    st.markdown("""
    <div class='greeting-box'>
        👋 Assalamualaikum!<br>
        Pehle apna naam batayein taake main aapko address kar sakoon 😊
    </div>
    """, unsafe_allow_html=True)

    name_input = st.text_input("**Apna naam likhein:**", placeholder="Mishal, Abdullah, Fatima...")

    if name_input:
        st.session_state.user_name = name_input.strip()
        st.rerun()
    else:
        st.stop()

# ==========================================
# SESSION STATE INITIALIZATION
# ==========================================
if "logs" not in st.session_state:
    st.session_state.logs = []

# ==========================================
# MOTIVATIONAL QUOTES DATABASE
# ==========================================
quotes = [
    f"💪 {st.session_state.user_name}, The only limit is your mind. Keep going!",
    f"⏰ {st.session_state.user_name}, Don't watch the clock; do what it does.",
    f"🚀 {st.session_state.user_name}, Procrastination is the thief of time. Take action NOW!",
    f"🎯 {st.session_state.user_name}, You didn't come this far to only come this far.",
    f"⚡ {st.session_state.user_name}, Small daily improvements are the key to success.",
    f"🌟 {st.session_state.user_name}, Start where you are. Use what you have. Do what you can.",
    f"🔥 {st.session_state.user_name}, Your future self is watching you right now!",
    f"💡 {st.session_state.user_name}, The best time to plant a tree was 20 years ago. The second best time is NOW!"
]

# ==========================================
# SIDEBAR - INPUT SECTION
# ==========================================
with st.sidebar:
    st.markdown(f"## 👋 Assalamualaikum, **{st.session_state.user_name}**!")
    st.markdown("### 📝 Apni Activity Add Karein")

    col1, col2 = st.columns(2)
    with col1:
        start = st.text_input("⏰ Start Time", "09:00")
    with col2:
        end = st.text_input("⌛ End Time", "10:00")

    activity = st.text_input("📌 Activity Name", "Study")

    st.markdown("**💡 Examples:**")
    st.caption("Study, Namaz, Quran, Neend (7-8 ghante), Zyada Sona, Instagram, YouTube")

    col_btn1, col_btn2 = st.columns(2)
    with col_btn1:
        if st.button("➕ Add Activity", use_container_width=True):
            if start and end and activity:
                st.session_state.logs.append(f"{start}-{end}  {activity}")
                st.success(f"✅ Added: {activity}")
            else:
                st.error("Please fill all fields")

    with col_btn2:
        if st.button("🗑️ Clear All", use_container_width=True):
            st.session_state.logs.clear()
            st.success("Cleared!")

    st.divider()

    st.markdown("### 📋 Aaj Ki Diary")
    if st.session_state.logs:
        for i, log in enumerate(st.session_state.logs, 1):
            st.markdown(f"**{i}.** `{log}`")
    else:
        st.info("Koi activity add nahi ki abhi")

    st.divider()

    st.markdown("### 🔊 Settings")
    sound_enabled = st.checkbox("Sound Alert On/Off", value=True)

# ==========================================
# GREETING
# ==========================================
st.markdown(f"""
<div class='greeting-box'>
    💚 Welcome back, <strong>{st.session_state.user_name}</strong>!<br>
    Main aapki productivity track karne mein madad karunga.
</div>
""", unsafe_allow_html=True)

# ==========================================
# MOTIVATIONAL QUOTE
# ==========================================
quote_placeholder = st.empty()
random_quote = random.choice(quotes)
quote_placeholder.info(f"✨ **Aaj Ka Motivation:** {random_quote}")

# ==========================================
# ANALYZE BUTTON
# ==========================================
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    analyze_clicked = st.button("🔍 Analyze My Day", type="primary", use_container_width=True)

if analyze_clicked:
    if len(st.session_state.logs) == 0:
        st.warning(f"⚠️ {st.session_state.user_name}, pehle kuch activities add karein!")
        st.stop()

    # ==========================================
    # KEYWORDS
    # ==========================================
    productive_keywords = [
        "study", "read", "work", "coding", "assignment", "class", "lecture",
        "homework", "exam", "project", "research",
        "namaz", "prayer", "quran", "ibadat", "tilawat",
        "neend", "so gya", "7 ghante", "8 ghante", "proper neend", "achi neend",
        "power nap", "short sleep", "20 min nap",
        "exercise", "gym", "walk", "running"
    ]

    unproductive_keywords = [
        "instagram", "facebook", "youtube", "tiktok", "game", "netflix",
        "snapchat", "reels", "scroll", "twitter", "reddit",
        "zyada sona", "ziada sona", "zyada neend", "ziada neend",
        "oversleep", "long sleep", "12 ghante", "sofa", "lazy", "bakwaas"
    ]

    productive_time = 0
    unproductive_time = 0
    tasks = []
    task_list = []

    for entry in st.session_state.logs:
        try:
            parts = entry.split("  ")
            if len(parts) != 2:
                continue

            time_range = parts[0]
            activity_name = parts[1].lower()

            times = time_range.split("-")
            start_h, start_m = map(int, times[0].split(":"))
            end_h, end_m = map(int, times[1].split(":"))

            start_total = start_h * 60 + start_m
            end_total = end_h * 60 + end_m
            duration_min = end_total - start_total

            if duration_min <= 0:
                continue

            duration_hr = duration_min / 60

            is_productive = False
            for word in productive_keywords:
                if word in activity_name:
                    is_productive = True
                    break

            for word in unproductive_keywords:
                if word in activity_name:
                    is_productive = False
                    break

            if is_productive:
                productive_time += duration_hr
                tasks.append(f"✅ {activity_name}: {duration_hr:.1f}h")
                task_list.append({"Activity": activity_name.capitalize(), "Hours": duration_hr, "Type": "Productive"})
            else:
                unproductive_time += duration_hr
                tasks.append(f"❌ {activity_name}: {duration_hr:.1f}h")
                task_list.append({"Activity": activity_name.capitalize(), "Hours": duration_hr, "Type": "Unproductive"})
        except:
            continue

    total_time = productive_time + unproductive_time
    score = int((productive_time / total_time) * 100) if total_time > 0 else 0

    # ==========================================
    # SOUND ALERT
    # ==========================================
    if sound_enabled and score < 50:
        sound_html = """
        <audio autoplay>
            <source src="https://www.soundjay.com/misc/sounds/bell-ringing-05.mp3" type="audio/mpeg">
        </audio>
        """
        st.components.v1.html(sound_html, height=0)
        time.sleep(0.5)

    # ==========================================
    # METRICS
    # ==========================================
    st.markdown("## 📊 Performance Metrics")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class='custom-card' style='text-align:center'>
            <h3>✅ Productive</h3>
            <h2 style='color:#00e676'>{productive_time:.1f} hrs</h2>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class='custom-card' style='text-align:center'>
            <h3>❌ Unproductive</h3>
            <h2 style='color:#DC143C'>{unproductive_time:.1f} hrs</h2>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        color = "#075E54" if score >= 70 else ("#FFA500" if score >= 50 else "#DC143C")
        st.markdown(f"""
        <div class='custom-card' style='text-align:center'>
            <h3>📈 Score</h3>
            <h2 style='color:{color}'>{score}%</h2>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class='custom-card' style='text-align:center'>
            <h3>⏱️ Total</h3>
            <h2 style='color:#ffcc00'>{total_time:.1f} hrs</h2>
        </div>
        """, unsafe_allow_html=True)

    # ==========================================
    # PIE CHART
    # ==========================================
    st.markdown("---")
    st.markdown("## 📊 Activity Distribution")

    fig_pie = px.pie(
        values=[productive_time, unproductive_time],
        names=["Productive", "Unproductive"],
        title=f"{st.session_state.user_name} Ki Productivity",
        color_discrete_sequence=["#00e676", "#ff5e3a"],
        hole=0.4
    )
    fig_pie.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="white",
        title_font_color="white"
    )
    st.plotly_chart(fig_pie, use_container_width=True)

    # ==========================================
    # ACTIVITY BREAKDOWN TABLE
    # ==========================================
    st.markdown("---")
    st.markdown("## 📋 Detailed Activity Breakdown")

    df_display = pd.DataFrame(task_list)
    st.dataframe(df_display, use_container_width=True, hide_index=True)

    # ==========================================
    # FINAL VERDICT
    # ==========================================
    st.markdown("---")
    st.markdown("## 💬 Final Verdict")

    if score >= 70:
        st.success(f"🎉 **Ap to boht busy insan ho {st.session_state.user_name}!** Mashallah, keep it up! 💪")
        st.balloons()
    else:
        st.error(f"😅 **Total farig ho Ap to {st.session_state.user_name}!** Kal se serious ho jao! 😤")
        st.snow()

# ==========================================
# REFRESH QUOTE BUTTON
# ==========================================
if st.button("🔄 Naya Motivation Lo"):
    new_quote = random.choice(quotes)
    quote_placeholder.info(f"✨ **Aaj Ka Motivation:** {new_quote}")

# ==========================================
# FOOTER
# ==========================================
st.markdown("---")
st.markdown(f"""
<div style='text-align: center; background: linear-gradient(135deg, #ff5e3a, #ff9a00, #ffcc00); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-weight: 600; font-family: Poppins, sans-serif;'>
    💚 Procrastination Pattern Detector | Designed for <strong>{st.session_state.user_name}</strong> | Stay Productive!
</div>
""", unsafe_allow_html=True)