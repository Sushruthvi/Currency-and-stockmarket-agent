"""
Streamlit UX for the Currency & Stock Market LLM Agent.
Framework: LangChain | LLM: Groq | Tools: Yahoo Finance, ExchangeRate-API, Google Maps.
"""

import os
import re

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from agent import create_agent, run_agent

# Page config
st.set_page_config(
    page_title="Currency & Stock Market Agent",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for interactive UI
st.markdown("""
<style>
    /* Main background and typography */
    .stApp {
        background: linear-gradient(165deg, #0f172a 0%, #1e293b 40%, #0f172a 100%);
    }
    h1, h2, h3 { color: #f1f5f9; font-weight: 600; }
    .stMarkdown p { color: #cbd5e1; }

    /* Card containers */
    .result-card {
        background: linear-gradient(145deg, #1e293b 0%, #334155 100%);
        border: 1px solid #475569;
        border-radius: 12px;
        padding: 1.25rem;
        margin: 0.75rem 0;
        box-shadow: 0 4px 14px rgba(0,0,0,0.25);
    }
    .prompt-chip {
        display: inline-block;
        background: #334155;
        color: #e2e8f0;
        padding: 0.4rem 0.9rem;
        border-radius: 999px;
        margin: 0.25rem;
        border: 1px solid #475569;
        cursor: pointer;
        transition: all 0.2s;
        font-size: 0.9rem;
    }
    .prompt-chip:hover {
        background: #475569;
        border-color: #64748b;
        transform: translateY(-1px);
    }
    .metric-card {
        background: linear-gradient(135deg, #1e3a5f 0%, #1e293b 100%);
        border: 1px solid #3b82f6;
        border-radius: 10px;
        padding: 1rem 1.25rem;
        text-align: center;
        margin: 0.5rem 0;
    }
    .metric-card .label { color: #94a3b8; font-size: 0.85rem; }
    .metric-card .value { color: #f1f5f9; font-size: 1.25rem; font-weight: 600; }
    .map-link-card {
        background: #1e293b;
        border: 1px solid #475569;
        border-radius: 10px;
        padding: 1rem;
        margin: 0.5rem 0;
        transition: transform 0.2s;
    }
    .map-link-card:hover { transform: scale(1.01); }
    .sidebar .stMarkdown { color: #94a3b8; }
    div[data-testid="stSidebar"] { background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%); }
    .stButton > button {
        border-radius: 8px;
        font-weight: 500;
        transition: all 0.2s;
    }
    .stButton > button:hover { transform: translateY(-1px); box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3); }
    .history-badge {
        font-size: 0.75rem;
        color: #94a3b8;
        margin-top: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Controls")
    st.caption("Quick select a country to fill the prompt")

    COUNTRIES = [
        ("🇯🇵 Japan", "Japan"),
        ("🇮🇳 India", "India"),
        ("🇺🇸 United States", "US"),
        ("🇰🇷 South Korea", "South Korea"),
        ("🇨🇳 China", "China"),
        ("🇬🇧 United Kingdom", "UK"),
    ]
    for label, country in COUNTRIES:
        if st.button(label, key=f"side_{country}", use_container_width=True):
            st.session_state["prompt"] = f"Give me currency and stock market details for {country}"
            st.rerun()

    st.divider()
    st.subheader("🔑 API Status")
    groq_ok = bool(os.getenv("GROQ_API_KEY", "").strip())
    st.markdown("**Groq** " + ("✅ Set" if groq_ok else "❌ Not set"))
    if not groq_ok:
        st.caption("Add GROQ_API_KEY to `.env`")
    rate_ok = bool(os.getenv("EXCHANGERATE_API_KEY", "").strip())
    st.markdown("**ExchangeRate** " + ("✅ Set" if rate_ok else "⬜ Optional (using Frankfurter)"))
    st.divider()
    st.caption("Tools: Yahoo Finance, ExchangeRate-API / Frankfurter, Google Maps")

# Main area
st.title("🌍 Currency & Stock Market Details")
st.caption("Powered by LangChain + Groq • Ask for any supported country")

# Quick-select chips
st.markdown("**Quick select country**")
chip_cols = st.columns(6)
default_prompt = "Give me currency and stock market details for Japan"
prompt_value = st.session_state.get("prompt", default_prompt)
sample_prompts = [
    "Give me currency and stock market details for Japan",
    "Give me currency and stock market details for India",
    "Give me currency and stock market details for US",
    "Give me currency and stock market details for South Korea",
    "Give me currency and stock market details for China",
    "Give me currency and stock market details for UK",
]
for i, text in enumerate(sample_prompts):
    with chip_cols[i]:
        if st.button(
            text.split()[-1],
            key=f"chip_{i}",
            use_container_width=True,
            type="primary" if prompt_value == text else "secondary",
        ):
            st.session_state["prompt"] = text
            st.rerun()

# Prompt input
user_input = st.text_area(
    "Or type your own prompt",
    value=prompt_value,
    height=100,
    placeholder="e.g. Give me currency and stock market details for India",
    help="Supported: Japan, India, US, South Korea, China, UK",
)
st.caption(f"Characters: {len(user_input)}")

# Action buttons
col1, col2, col3, col4, col5 = st.columns([1, 1, 2, 1, 1])
with col1:
    run_clicked = st.button("🚀 Get details", type="primary", use_container_width=True)
with col2:
    clear_clicked = st.button("🗑️ Clear result", use_container_width=True)
if clear_clicked and "last_answer" in st.session_state:
    del st.session_state["last_answer"]
    if "last_prompt" in st.session_state:
        del st.session_state["last_prompt"]
    st.rerun()

if not user_input.strip():
    st.info("👆 Choose a country above or type a prompt, then click **Get details**.")
    st.stop()

# Run agent
if run_clicked:
    if not os.getenv("GROQ_API_KEY"):
        st.error("GROQ_API_KEY is not set. Add it to a `.env` file in the project root.")
        st.stop()
    with st.spinner("Calling tools and generating answer…"):
        try:
            agent = create_agent()
            answer = run_agent(agent, user_input.strip())
            st.session_state["last_answer"] = answer
            st.session_state["last_prompt"] = user_input.strip()
            # Keep last 5 prompts for history
            if "prompt_history" not in st.session_state:
                st.session_state["prompt_history"] = []
            history = st.session_state["prompt_history"]
            if user_input.strip() not in history:
                history = [user_input.strip()] + history[:4]
                st.session_state["prompt_history"] = history
        except Exception as e:
            st.exception(e)
            st.stop()
    st.rerun()

# Show result
if "last_answer" in st.session_state:
    answer = st.session_state["last_answer"]
    last_prompt = st.session_state.get("last_prompt", "")

    st.success(f"Result for: *{last_prompt[:60]}...*" if len(last_prompt) > 60 else f"Result for: *{last_prompt}*")

    # Download result as .txt
    st.download_button(
        "📥 Download result as text",
        data=answer,
        file_name="currency_stock_result.txt",
        mime="text/plain",
        use_container_width=False,
    )

    # Tabs: Summary, Maps, Raw
    tab1, tab2, tab3 = st.tabs(["📄 Summary", "📍 Map links", "📋 Raw text"])

    with tab1:
        st.markdown('<div class="result-card">', unsafe_allow_html=True)
        st.markdown(answer)
        st.markdown("</div>", unsafe_allow_html=True)

    with tab2:
        map_urls = re.findall(r"https://www\.google\.com/maps[^\s\)]+", answer)
        if map_urls:
            for i, url in enumerate(map_urls):
                st.link_button(f"🗺️ Open map {i + 1} in Google Maps", url, use_container_width=True)
        else:
            st.info("No map links found in this result.")

    with tab3:
        st.code(answer, language=None)

    # Prompt history: reuse a recent prompt
    if st.session_state.get("prompt_history"):
        with st.expander("🕐 Use again (recent prompts)"):
            for p in st.session_state["prompt_history"][:5]:
                label = p[:55] + "…" if len(p) > 55 else p
                if st.button(f"📌 {label}", key=f"hist_{hash(p) % 10**8}", use_container_width=True):
                    st.session_state["prompt"] = p
                    st.rerun()
