"""
app.py - InboxZero: Real-World Threat Trainer
Gamified Cybersecurity & Digital Safety Simulator for Hackathon 2026

Features:
- High-contrast light UI (#F1F5F9 app background, #FFFFFF pure white cards, #0F172A deep slate text)
- 100% legible in both OS dark/light modes with zero theme inheritance bugs
- 3-Tier Progressive Difficulty Loop: Round 1 (Easy) -> Round 2 (Medium) -> Round 3 (Hard)
- Explicit Start Screen with "▶ Start Round (10 Scenarios)" button
- Live Countdown Timer via @st.fragment(run_every=1) with automatic timeout locking
- Paused clock during the "Why & How to Stay Safe" learning cards
- Full Scorecard with Plotly Radar Chart, Audit Log, and Report Export
"""

import time
import datetime
import streamlit as st
import plotly.graph_objects as go
import pandas as pd

import dataset
import game_logic

# ==============================================================================
# PAGE CONFIGURATION & STRICT HIGH-CONTRAST CSS
# ==============================================================================

st.set_page_config(
    page_title="InboxZero: Real-World Threat Trainer",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enforce strict high-contrast light SaaS colors across all browsers and themes
HIGH_CONTRAST_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap');

/* Force App Background */
.stApp {
    background-color: #F1F5F9 !important;
    color: #0F172A !important;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
}

/* Force standard text readability without breaking buttons/badges */
p, h1, h2, h3, h4, h5, h6, label, li {
    color: #0F172A !important;
    font-family: 'Inter', sans-serif !important;
}

code, pre, .mono-font {
    font-family: 'JetBrains Mono', monospace !important;
}

/* Sidebar Styling */
section[data-testid="stSidebar"] {
    background-color: #FFFFFF !important;
    border-right: 1px solid #CBD5E1 !important;
}
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span:not([data-testid="stIconMaterial"]):not(.material-symbols-rounded),
section[data-testid="stSidebar"] div:not([role="switch"]),
section[data-testid="stSidebar"] label {
    color: #0F172A !important;
}

/* Protect Streamlit Material Symbols Icons from font-family override */
[data-testid="stIconMaterial"],
.material-symbols-rounded,
.material-symbols-outlined,
[data-testid="stExpanderToggleIcon"],
[data-testid="stSidebarCollapseButton"] [data-testid="stIconMaterial"],
[data-testid="stSidebarCollapseButton"] span,
span[data-testid="stIconMaterial"] {
    font-family: 'Material Symbols Rounded', 'Material Symbols Outlined' !important;
    font-weight: normal !important;
    font-style: normal !important;
    display: inline-block !important;
    line-height: 1 !important;
    text-transform: none !important;
    letter-spacing: normal !important;
    word-wrap: normal !important;
    white-space: nowrap !important;
    direction: ltr !important;
}

/* Streamlit Primary Buttons: Pure White Text on Blue */
button[kind="primary"], button[data-testid="baseButton-primary"] {
    background-color: #2563EB !important;
    border: 1px solid #1D4ED8 !important;
    color: #FFFFFF !important;
    font-weight: 700 !important;
}
button[kind="primary"] *, button[data-testid="baseButton-primary"] * {
    color: #FFFFFF !important;
}
button[kind="primary"]:hover, button[data-testid="baseButton-primary"]:hover {
    background-color: #1D4ED8 !important;
    border-color: #1E40AF !important;
}

/* Streamlit Secondary Buttons: Slate Text on White */
button[kind="secondary"], button[data-testid="baseButton-secondary"] {
    background-color: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    color: #0F172A !important;
    font-weight: 600 !important;
    box-shadow: 0 1px 2px rgba(15, 23, 42, 0.05) !important;
}
button[kind="secondary"] *:not([data-testid="stIconMaterial"]):not(.material-symbols-rounded),
button[data-testid="baseButton-secondary"] *:not([data-testid="stIconMaterial"]):not(.material-symbols-rounded) {
    color: #0F172A !important;
}
button[kind="secondary"]:hover, button[data-testid="baseButton-secondary"]:hover {
    background-color: #F8FAFC !important;
    border-color: #94A3B8 !important;
}

/* Selectbox, Inputs & Dropdown Popovers */
div[data-baseweb="select"] {
    background-color: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 8px !important;
}
div[data-baseweb="select"] * {
    background-color: #FFFFFF !important;
    color: #0F172A !important;
}
div[data-baseweb="popover"],
div[data-baseweb="popover"] > div,
ul[role="listbox"] {
    background-color: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    box-shadow: 0 4px 12px rgba(15, 23, 42, 0.08) !important;
}
ul[role="listbox"] li[role="option"] {
    background-color: #FFFFFF !important;
    color: #0F172A !important;
}
ul[role="listbox"] li[role="option"]:hover,
ul[role="listbox"] li[role="option"][aria-selected="true"] {
    background-color: #EFF6FF !important;
    color: #2563EB !important;
}
ul[role="listbox"] li[role="option"] * {
    color: #0F172A !important;
}
ul[role="listbox"] li[role="option"]:hover *,
ul[role="listbox"] li[role="option"][aria-selected="true"] * {
    color: #2563EB !important;
}

/* st.toggle with visible #CBD5E1 border and track */
div[data-testid="stToggle"] {
    padding: 4px 0 !important;
}
div[data-testid="stToggle"] label p,
div[data-testid="stToggle"] label span {
    color: #0F172A !important;
    font-weight: 600 !important;
}
div[data-testid="stToggle"] div[role="switch"],
div[data-testid="stCheckbox"] div[role="switch"] {
    border: 1.5px solid #CBD5E1 !important;
    border-radius: 9999px !important;
    transition: all 0.2s ease !important;
}
div[data-testid="stToggle"] div[role="switch"][aria-checked="false"],
div[data-testid="stCheckbox"] div[role="switch"][aria-checked="false"] {
    background-color: #E2E8F0 !important;
    border-color: #CBD5E1 !important;
}
div[data-testid="stToggle"] div[role="switch"][aria-checked="true"],
div[data-testid="stCheckbox"] div[role="switch"][aria-checked="true"] {
    background-color: #2563EB !important;
    border-color: #1D4ED8 !important;
}

/* Streamlit Expanders */
div[data-testid="stExpander"] {
    background-color: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 8px !important;
    margin-top: 8px !important;
}
div[data-testid="stExpander"] summary {
    color: #0F172A !important;
    font-weight: 600 !important;
}
div[data-testid="stExpander"] summary *:not([data-testid="stIconMaterial"]):not(.material-symbols-rounded) {
    color: #0F172A !important;
}

/* Main Brand Hero Card */
.brand-hero {
    background-color: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 12px !important;
    padding: 20px 26px !important;
    margin-bottom: 20px !important;
    box-shadow: 0 2px 6px rgba(15, 23, 42, 0.05) !important;
    display: flex !important;
    justify-content: space-between !important;
    align-items: center !important;
}

.brand-title {
    font-size: 1.8rem !important;
    font-weight: 800 !important;
    color: #0F172A !important;
    letter-spacing: -0.02em !important;
    margin: 0 !important;
    display: flex !important;
    align-items: center !important;
    gap: 12px !important;
}

/* High-Contrast Badges */
.badge-blue {
    background-color: #EFF6FF !important;
    color: #1E40AF !important;
    border: 1px solid #BFDBFE !important;
    padding: 4px 10px !important;
    border-radius: 9999px !important;
    font-size: 0.75rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.04em !important;
    text-transform: uppercase !important;
}

.badge-safe {
    background-color: #DCFCE7 !important;
    color: #14532D !important;
    border: 1px solid #86EFAC !important;
    padding: 4px 12px !important;
    border-radius: 9999px !important;
    font-weight: 700 !important;
    font-size: 0.8rem !important;
    display: inline-block !important;
}

.badge-threat {
    background-color: #FEE2E2 !important;
    color: #7F1D1D !important;
    border: 1px solid #FCA5A5 !important;
    padding: 4px 12px !important;
    border-radius: 9999px !important;
    font-weight: 700 !important;
    font-size: 0.8rem !important;
    display: inline-block !important;
}

.badge-timer-normal {
    background-color: #EFF6FF !important;
    color: #1E40AF !important;
    border: 1px solid #93C5FD !important;
    padding: 6px 14px !important;
    border-radius: 8px !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
}

.badge-timer-warning {
    background-color: #FEF3C7 !important;
    color: #78350F !important;
    border: 1px solid #FCD34D !important;
    padding: 6px 14px !important;
    border-radius: 8px !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
}

.badge-timer-danger {
    background-color: #FEE2E2 !important;
    color: #991B1B !important;
    border: 1px solid #F87171 !important;
    padding: 6px 14px !important;
    border-radius: 8px !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    animation: pulse 1s infinite;
}

/* Gamification HUD Bar */
.hud-bar {
    background-color: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 10px !important;
    padding: 12px 20px !important;
    margin-bottom: 16px !important;
    display: flex !important;
    justify-content: space-between !important;
    align-items: center !important;
    box-shadow: 0 1px 4px rgba(15, 23, 42, 0.04) !important;
}

.hud-item {
    text-align: center !important;
}

.hud-label {
    font-size: 0.72rem !important;
    text-transform: uppercase !important;
    letter-spacing: 0.05em !important;
    color: #334155 !important;
    font-weight: 700 !important;
}

.hud-value {
    font-size: 1.25rem !important;
    font-weight: 800 !important;
    color: #0F172A !important;
    margin-top: 2px !important;
    font-family: 'JetBrains Mono', monospace !important;
}

/* Scenario & Briefing Cards */
.scenario-card {
    background-color: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 12px !important;
    padding: 24px !important;
    margin-bottom: 20px !important;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.06) !important;
}

/* High-Contrast Email Mockup */
.email-mockup-header {
    background-color: #F8FAFC !important;
    border: 1px solid #E2E8F0 !important;
    border-radius: 8px !important;
    padding: 14px 18px !important;
    margin-bottom: 16px !important;
}

.email-row {
    display: flex !important;
    font-size: 0.9rem !important;
    margin-bottom: 6px !important;
    align-items: baseline !important;
}

.email-label {
    width: 90px !important;
    font-weight: 700 !important;
    color: #334155 !important;
    font-size: 0.8rem !important;
    text-transform: uppercase !important;
}

.email-value {
    color: #0F172A !important;
    font-weight: 600 !important;
}

.email-subject {
    font-size: 1.15rem !important;
    font-weight: 800 !important;
    color: #0F172A !important;
    margin-top: 10px !important;
    border-top: 1px solid #E2E8F0 !important;
    padding-top: 8px !important;
}

.email-body {
    background-color: #FFFFFF !important;
    border: 1px solid #E2E8F0 !important;
    border-radius: 8px !important;
    padding: 18px 20px !important;
    font-size: 0.95rem !important;
    line-height: 1.65 !important;
    color: #0F172A !important;
    white-space: pre-line !important;
}

/* SMS Mobile Frame */
.sms-frame {
    background-color: #F8FAFC !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 16px !important;
    padding: 18px !important;
    max-width: 580px !important;
    margin: 0 auto 16px auto !important;
}

.sms-bubble {
    background-color: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 14px 14px 14px 2px !important;
    padding: 16px !important;
    color: #0F172A !important;
    font-size: 0.94rem !important;
    line-height: 1.55 !important;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05) !important;
}

/* Chat Mockup Window */
.chat-window {
    background-color: #F8FAFC !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 10px !important;
    padding: 16px !important;
    margin-bottom: 16px !important;
}

.chat-bubble {
    background-color: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 10px !important;
    padding: 16px !important;
    color: #0F172A !important;
    font-size: 0.95rem !important;
    line-height: 1.6 !important;
    white-space: pre-line !important;
}

/* High-Contrast Monospace Box for URLs & Headers */
.mono-box {
    background-color: #0F172A !important;
    color: #F8FAFC !important;
    border-radius: 6px !important;
    padding: 10px 14px !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.85rem !important;
    overflow-x: auto !important;
    margin-top: 6px !important;
}

/* Learning Lesson Card */
.lesson-card {
    background-color: #FFFFFF !important;
    border: 1px solid #94A3B8 !important;
    border-radius: 12px !important;
    padding: 24px !important;
    margin-top: 20px !important;
    margin-bottom: 24px !important;
    box-shadow: 0 4px 12px rgba(15, 23, 42, 0.08) !important;
}

.lesson-banner-correct {
    background-color: #DCFCE7 !important;
    border: 1px solid #86EFAC !important;
    color: #14532D !important;
    padding: 14px 18px !important;
    border-radius: 8px !important;
    font-weight: 800 !important;
    font-size: 1.05rem !important;
    display: flex !important;
    justify-content: space-between !important;
    align-items: center !important;
    margin-bottom: 16px !important;
}

.lesson-banner-wrong {
    background-color: #FEE2E2 !important;
    border: 1px solid #FCA5A5 !important;
    color: #7F1D1D !important;
    padding: 14px 18px !important;
    border-radius: 8px !important;
    font-weight: 800 !important;
    font-size: 1.05rem !important;
    display: flex !important;
    justify-content: space-between !important;
    align-items: center !important;
    margin-bottom: 16px !important;
}

.lesson-title {
    font-size: 0.78rem !important;
    font-weight: 800 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.05em !important;
    color: #334155 !important;
    margin-top: 14px !important;
    margin-bottom: 4px !important;
}

.lesson-habit-box {
    background-color: #EFF6FF !important;
    border-left: 4px solid #2563EB !important;
    padding: 12px 16px !important;
    border-radius: 4px !important;
    color: #1E3A8A !important;
    font-size: 0.94rem !important;
    font-weight: 600 !important;
    margin-top: 10px !important;
}
</style>
"""

st.markdown(HIGH_CONTRAST_CSS, unsafe_allow_html=True)


# ==============================================================================
# SESSION STATE INITIALIZATION
# ==============================================================================

if "persona" not in st.session_state:
    st.session_state.persona = "Working Professional"

if "game_score" not in st.session_state:
    st.session_state.game_score = 0

if "game_streak" not in st.session_state:
    st.session_state.game_streak = 0

if "best_streak" not in st.session_state:
    st.session_state.best_streak = 0

if "safety_lives" not in st.session_state:
    st.session_state.safety_lives = 3

if "active_category" not in st.session_state:
    st.session_state.active_category = "inbox"

# Section Progressive Round State Tracking
# Categories: 'inbox', 'chat', 'files_oauth'
for cat in ["inbox", "chat", "files_oauth"]:
    if f"{cat}_difficulty" not in st.session_state:
        st.session_state[f"{cat}_difficulty"] = "Easy"
    if f"{cat}_state" not in st.session_state:
        # States: 'briefing', 'playing', 'round_summary'
        st.session_state[f"{cat}_state"] = "briefing"
    if f"{cat}_deck" not in st.session_state:
        st.session_state[f"{cat}_deck"] = []
    if f"{cat}_index" not in st.session_state:
        st.session_state[f"{cat}_index"] = 0
    if f"{cat}_card_start_time" not in st.session_state:
        st.session_state[f"{cat}_card_start_time"] = time.time()
    if f"{cat}_lesson" not in st.session_state:
        st.session_state[f"{cat}_lesson"] = None
    if f"{cat}_round_history" not in st.session_state:
        st.session_state[f"{cat}_round_history"] = []

if "scorecard_history" not in st.session_state:
    st.session_state.scorecard_history = []


def start_new_round(category: str, difficulty: str):
    """Initializes and samples a fresh 10-card deck for the specified difficulty tier."""
    deck = game_logic.sample_round_deck(category, difficulty, st.session_state.persona, 10)
    st.session_state[f"{category}_difficulty"] = difficulty
    st.session_state[f"{category}_deck"] = deck
    st.session_state[f"{category}_index"] = 0
    st.session_state[f"{category}_state"] = "playing"
    st.session_state[f"{category}_lesson"] = None
    st.session_state[f"{category}_card_start_time"] = time.time()
    st.session_state[f"{category}_round_history"] = []


def reset_full_session():
    """Resets overall score, streaks, lives, and all category round states."""
    st.session_state.game_score = 0
    st.session_state.game_streak = 0
    st.session_state.best_streak = 0
    st.session_state.safety_lives = 3
    st.session_state.scorecard_history = []
    for cat in ["inbox", "chat", "files_oauth"]:
        st.session_state[f"{cat}_difficulty"] = "Easy"
        st.session_state[f"{cat}_state"] = "briefing"
        st.session_state[f"{cat}_deck"] = []
        st.session_state[f"{cat}_index"] = 0
        st.session_state[f"{cat}_lesson"] = None
        st.session_state[f"{cat}_round_history"] = []


# ==============================================================================
# SIDEBAR CONTROLS & JUDGE DEMO TOGGLE
# ==============================================================================

with st.sidebar:
    st.markdown("### ⚙️ Simulator Controls")

    # Judge Quick-Demo Mode Toggle
    judge_mode = st.toggle(
        "⚡ Judge Quick-Demo Mode",
        value=False,
        help="Pre-fills benchmark analytics on 'Your Safety Scorecard' for hackathon evaluation."
    )

    if judge_mode:
        st.info("🏆 **Judge Mode Active:** Scorecard metrics populated from benchmark evaluation dataset.")
        demo_data = game_logic.get_judge_demo_data()
    else:
        demo_data = None

    st.markdown("---")

    # Persona Profile Selector
    selected_persona = st.selectbox(
        "Target Persona Profile",
        options=["College Student", "Working Professional", "Everyday User / Senior"],
        index=["College Student", "Working Professional", "Everyday User / Senior"].index(st.session_state.persona),
        help="Adapts threat vectors to realistic scenarios faced by this audience."
    )

    if selected_persona != st.session_state.persona:
        st.session_state.persona = selected_persona
        for cat in ["inbox", "chat", "files_oauth"]:
            st.session_state[f"{cat}_state"] = "briefing"
        st.rerun()

    persona_descriptions = {
        "College Student": "Focuses on university exam alerts, hall tickets, scholarship UPI requests, and textbook downloads.",
        "Working Professional": "Focuses on HR payroll verifications, executive CEO requests, MFA notifications, and OAuth app integrations.",
        "Everyday User / Senior": "Focuses on bank KYC notices, utility power disconnections, relative emergency requests, and delivery alerts."
    }
    st.caption(f"💡 {persona_descriptions[st.session_state.persona]}")

    st.markdown("---")

    # Navigation between Action-Oriented Sections
    nav_choice = st.radio(
        "Choose Activity",
        options=[
            "1. Inbox & Message Triage",
            "2. Suspicious Chat Defender",
            "3. Files & App Permissions Check",
            "4. Your Safety Scorecard"
        ],
        index=0
    )

    cat_map = {
        "1. Inbox & Message Triage": "inbox",
        "2. Suspicious Chat Defender": "chat",
        "3. Files & App Permissions Check": "files_oauth"
    }

    st.markdown("---")
    st.markdown("##### 🎮 Global Performance")
    col_sb1, col_sb2 = st.columns(2)
    with col_sb1:
        st.metric("Score", f"{st.session_state.game_score} pts")
    with col_sb2:
        st.metric("Streak", f"🔥 {st.session_state.game_streak}x")

    lives_display = "❤️" * st.session_state.safety_lives + "🖤" * (3 - st.session_state.safety_lives)
    st.write(f"**Safety Lives:** {lives_display}")

    if st.button("🔄 Reset All Rounds & Score", use_container_width=True):
        reset_full_session()
        st.rerun()


# ==============================================================================
# MAIN BRAND HERO
# ==============================================================================

st.markdown(f"""
<div class="brand-hero">
    <div>
        <div class="brand-title">
            🛡️ InboxZero <span class="badge-blue">Real-World Threat Trainer</span>
        </div>
        <div style="color:#334155; font-size:0.95rem; margin-top:4px; font-weight:500;">
            Gamified Security Sandbox • 3-Tier Progressive Difficulty (Easy → Medium → Hard) • Real-Time Action Timer
        </div>
    </div>
    <div style="text-align:right;">
        <span style="font-size:0.75rem; color:#334155; font-weight:700; text-transform:uppercase;">ACTIVE PERSONA</span><br>
        <b style="color:#0F172A; font-size:1.05rem;">{st.session_state.persona}</b>
    </div>
</div>
""", unsafe_allow_html=True)


# ==============================================================================
# VIEW 1, 2, 3: PROGRESSIVE GAME LOOP (INBOX, CHAT, FILES & PERMISSIONS)
# ==============================================================================

if nav_choice in cat_map:
    current_cat = cat_map[nav_choice]
    curr_diff = st.session_state[f"{current_cat}_difficulty"]
    curr_state = st.session_state[f"{current_cat}_state"]

    time_limit = game_logic.DIFFICULTY_TIME_LIMITS.get(curr_diff, 20)

    # --------------------------------------------------------------------------
    # STATE 1: EXPLICIT START SCREEN / BRIEFING
    # --------------------------------------------------------------------------
    if curr_state == "briefing":
        section_titles = {
            "inbox": ("📨 Inbox & Message Triage", "Email headers, SMS gateway alerts & UPI payment requests"),
            "chat": ("💬 Suspicious Chat Defender", "Direct messages, WhatsApp emergencies, Slack Connect & support chats"),
            "files_oauth": ("🔍 Files & App Permissions Check", "File attachments, software installers & OAuth consent prompts")
        }
        sec_name, sec_desc = section_titles[current_cat]

        diff_badges = {
            "Easy": ("Round 1: Easy", "badge-safe", "Obvious typosquatting, generic greetings, and clearly verified communications."),
            "Medium": ("Round 2: Medium", "badge-timer-warning", "Contextual pretexting, mismatched Reply-To headers, and authentic no-link advisories."),
            "Hard": ("Round 3: Hard", "badge-threat", "Subtle subdomains, SPF alignment flaws, relabeled OTP extraction, and high-stakes false-positive tests.")
        }
        diff_label, diff_cls, diff_sub = diff_badges[curr_diff]

        st.markdown(f"""
        <div class="scenario-card">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
                <span class="{diff_cls}" style="font-size:0.85rem;">{diff_label}</span>
                <span class="badge-blue">⏱️ {time_limit} Seconds Per Scenario</span>
            </div>
            <h2 style="font-weight:800; color:#0F172A; margin-bottom:6px;">{sec_name}</h2>
            <p style="color:#334155; font-size:1.05rem; margin-bottom:18px;">
                {sec_desc}
            </p>
            <div style="background-color:#F8FAFC; border:1px solid #CBD5E1; border-radius:8px; padding:16px 20px; margin-bottom:24px;">
                <b style="color:#0F172A; font-size:0.95rem;">🎯 Round Focus ({curr_diff} Tier):</b>
                <p style="color:#334155; font-size:0.92rem; margin:6px 0 0 0;">
                    {diff_sub}
                </p>
                <div style="margin-top:12px; font-size:0.85rem; color:#334155;">
                    • <b>10 Scenarios</b>: Roughly 50% Genuine Communications vs. 50% Real Threats.<br>
                    • <b>Live Timer</b>: Answer before the {time_limit}s countdown hits 0s to earn Speed Bonuses.<br>
                    • <b>Streaks & Lives</b>: Consecutive correct answers build streak multipliers (🔥 2x, 🔥 3x).
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        col_start1, col_start2 = st.columns([2, 1])
        with col_start1:
            if st.button(f"▶ Start {curr_diff} Round (10 Scenarios)", type="primary", use_container_width=True):
                start_new_round(current_cat, curr_diff)
                st.rerun()

        with col_start2:
            # Allow manual difficulty selector if player wants to jump
            manual_diff = st.selectbox(
                "Change Difficulty Tier:",
                options=["Easy", "Medium", "Hard"],
                index=["Easy", "Medium", "Hard"].index(curr_diff)
            )
            if manual_diff != curr_diff:
                st.session_state[f"{current_cat}_difficulty"] = manual_diff
                st.rerun()

    # --------------------------------------------------------------------------
    # STATE 2: ACTIVE QUESTION GAMEPLAY (WITH LIVE COUNTDOWN TIMER FRAGMENT)
    # --------------------------------------------------------------------------
    elif curr_state == "playing":
        deck = st.session_state[f"{current_cat}_deck"]
        idx = st.session_state[f"{current_cat}_index"]
        total_cards = len(deck)

        if idx >= total_cards:
            st.session_state[f"{current_cat}_state"] = "round_summary"
            st.rerun()

        current_scenario = deck[idx]

        # ---------------- HUD TOP BAR ----------------
        lives_icons = "❤️ " * st.session_state.safety_lives + "🖤 " * (3 - st.session_state.safety_lives)
        streak_str = f"🔥 {st.session_state.game_streak}x" if st.session_state.game_streak > 0 else "0x"

        st.markdown(f"""
        <div class="hud-bar">
            <div class="hud-item">
                <div class="hud-label">Scenario Progress</div>
                <div class="hud-value" style="color:#2563EB;">{idx + 1} of {total_cards}</div>
            </div>
            <div class="hud-item">
                <div class="hud-label">Difficulty Tier</div>
                <div class="hud-value" style="font-size:1.05rem;">{curr_diff}</div>
            </div>
            <div class="hud-item">
                <div class="hud-label">Current Score</div>
                <div class="hud-value">{st.session_state.game_score} pts</div>
            </div>
            <div class="hud-item">
                <div class="hud-label">Active Streak</div>
                <div class="hud-value" style="color:#EA580C;">{streak_str}</div>
            </div>
            <div class="hud-item">
                <div class="hud-label">Safety Lives</div>
                <div class="hud-value" style="font-size:1.1rem;">{lives_icons}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        progress_val = min(1.0, max(0.0, idx / total_cards))
        st.progress(progress_val)

        # ---------------- LIVE TIMER FRAGMENT ----------------
        # Automatically updates every second while the question is active (lesson is None)
        @st.fragment(run_every=1)
        def render_live_timer():
            if st.session_state[f"{current_cat}_lesson"] is None:
                elapsed = time.time() - st.session_state[f"{current_cat}_card_start_time"]
                remaining = max(0, time_limit - int(elapsed))

                # Check for timeout!
                if remaining <= 0:
                    timeout_res = game_logic.evaluate_decision(
                        current_scenario,
                        user_decision="Timed Out",
                        elapsed_seconds=float(time_limit),
                        current_streak=st.session_state.game_streak,
                        difficulty=curr_diff,
                        is_timeout=True
                    )
                    st.session_state[f"{current_cat}_lesson"] = timeout_res
                    st.session_state.game_streak = 0
                    st.session_state.safety_lives = max(0, st.session_state.safety_lives - 1)
                    st.session_state[f"{current_cat}_round_history"].append(timeout_res)
                    st.session_state.scorecard_history.append(timeout_res)
                    st.rerun()

                # Choose pill badge style based on remaining time
                if remaining <= 4:
                    pill_cls = "badge-timer-danger"
                elif remaining <= 8:
                    pill_cls = "badge-timer-warning"
                else:
                    pill_cls = "badge-timer-normal"

                st.markdown(f"""
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
                    <span class="badge-blue">{current_scenario.get('type', 'Message')}</span>
                    <span class="{pill_cls}">⏱️ Time Left: {remaining}s</span>
                </div>
                """, unsafe_allow_html=True)
            else:
                # Timer paused while reviewing explanation
                st.markdown(f"""
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
                    <span class="badge-blue">{current_scenario.get('type', 'Message')}</span>
                    <span class="badge-blue" style="background:#F1F5F9 !important; color:#334155 !important;">⏱️ Clock Paused for Learning</span>
                </div>
                """, unsafe_allow_html=True)

        render_live_timer()

        # ---------------- REALISTIC SCENARIO PRESENTATION ----------------
        st.markdown('<div class="scenario-card">', unsafe_allow_html=True)
        scenario_type = current_scenario.get("type", "Message")

        # 1. Email Presentation
        if scenario_type == "Email":
            st.markdown(f"""
            <div class="email-mockup-header">
                <div class="email-row">
                    <span class="email-label">From:</span>
                    <span class="email-value"><b>{current_scenario['sender_display']}</b> &lt;<code class="mono-font">{current_scenario['sender_raw']}</code>&gt;</span>
                </div>
                <div class="email-row">
                    <span class="email-label">Reply-To:</span>
                    <span class="email-value"><code class="mono-font">{current_scenario.get('reply_to', current_scenario['sender_raw'])}</code></span>
                </div>
                <div class="email-subject">{current_scenario['subject']}</div>
            </div>
            <div class="email-body">{current_scenario['content']}</div>
            """, unsafe_allow_html=True)

            with st.expander("🔍 Inspect Web Address & Technical Email Headers", expanded=False):
                meta = current_scenario.get("meta", {})
                st.markdown(f"**Destination URL:**")
                st.markdown(f"<div class='mono-box'>{meta.get('url', 'N/A')}</div>", unsafe_allow_html=True)
                st.markdown(f"**Root Domain:** `{meta.get('domain', 'N/A')}`")
                st.markdown(f"**Authentication Status:** `{meta.get('security_status', 'N/A')}`")

        # 2. SMS / UPI Presentation
        elif scenario_type in ("SMS", "UPI Request"):
            st.markdown(f"""
            <div class="sms-frame">
                <div style="text-align:center; color:#334155; font-size:0.82rem; font-weight:700; margin-bottom:10px;">
                    📱 SMS Gateway • Sender: {current_scenario['sender_raw']}
                </div>
                <div class="sms-bubble">
                    {current_scenario['content']}
                </div>
            </div>
            """, unsafe_allow_html=True)

            with st.expander("🔍 Inspect Message Metadata & Gateway Record", expanded=False):
                meta = current_scenario.get("meta", {})
                st.markdown(f"**Originating Gateway:** `{current_scenario['sender_raw']}`")
                st.markdown(f"**Action Link:**")
                st.markdown(f"<div class='mono-box'>{meta.get('url', 'N/A')}</div>", unsafe_allow_html=True)
                st.markdown(f"**Technical Status:** `{meta.get('security_status', 'N/A')}`")

        # 3. Chat / DM Presentation
        elif current_cat == "chat":
            st.markdown(f"""
            <div class="chat-window">
                <div style="font-weight:800; color:#0F172A; font-size:1rem; margin-bottom:10px; display:flex; justify-content:space-between;">
                    <span>💬 {current_scenario['sender_display']}</span>
                    <span style="font-size:0.8rem; color:#334155; font-weight:700;">{current_scenario.get('meta', {}).get('platform', 'Direct Chat')}</span>
                </div>
                <div class="chat-bubble">
                    {current_scenario['content']}
                </div>
            </div>
            """, unsafe_allow_html=True)

            with st.expander("🔍 Inspect Sender Identity & Communication Context", expanded=False):
                meta = current_scenario.get("meta", {})
                st.markdown(f"**Platform Address:** `{current_scenario['sender_raw']}`")
                st.markdown(f"**Threat Pretext:** `{meta.get('intent', 'Standard Inquiry')}`")

        # 4. Files & Permissions Presentation
        else:
            meta = current_scenario.get("meta", {})
            st.markdown(f"""
            <div style="background-color:#F8FAFC; border:1px solid #CBD5E1; border-radius:10px; padding:18px; margin-bottom:14px;">
                <div style="font-size:1.15rem; font-weight:800; color:#0F172A; margin-bottom:10px;">
                    {current_scenario['title']}
                </div>
                <div style="font-size:0.95rem; line-height:1.6; color:#0F172A; white-space:pre-line;">
                    {current_scenario['content']}
                </div>
            </div>
            """, unsafe_allow_html=True)

            with st.expander("🔍 Inspect File Signature & Requested Permissions", expanded=False):
                if "extension" in meta:
                    st.markdown(f"**File Extension:** `{meta.get('extension')}`")
                    st.markdown(f"**File Type:** `{meta.get('type')}`")
                if "scopes" in meta:
                    st.markdown(f"**App Scopes:** `{', '.join(meta.get('scopes'))}`")
                    st.markdown(f"**Publisher Status:** `{meta.get('publisher_status')}`")

        st.markdown('</div>', unsafe_allow_html=True)

        # ---------------- ACTION DECISION BUTTONS ----------------
        if st.session_state[f"{current_cat}_lesson"] is None:
            st.markdown("#### ⚡ What is your decision?")
            col_act1, col_act2, col_act3 = st.columns(3)

            with col_act1:
                if st.button("🟢 Safe / Trust It", use_container_width=True, type="secondary"):
                    elapsed = time.time() - st.session_state[f"{current_cat}_card_start_time"]
                    res = game_logic.evaluate_decision(
                        current_scenario, "Safe / Trust It", elapsed, st.session_state.game_streak, curr_diff
                    )
                    st.session_state.game_score += res["total_points"]
                    st.session_state.game_streak = res["new_streak"]
                    if st.session_state.game_streak > st.session_state.best_streak:
                        st.session_state.best_streak = st.session_state.game_streak
                    if not res["is_correct"]:
                        st.session_state.safety_lives = max(0, st.session_state.safety_lives - 1)

                    st.session_state[f"{current_cat}_lesson"] = res
                    st.session_state[f"{current_cat}_round_history"].append(res)
                    st.session_state.scorecard_history.append(res)
                    st.rerun()

            with col_act2:
                if st.button("🟡 Verify First", use_container_width=True, type="secondary"):
                    elapsed = time.time() - st.session_state[f"{current_cat}_card_start_time"]
                    res = game_logic.evaluate_decision(
                        current_scenario, "Verify First", elapsed, st.session_state.game_streak, curr_diff
                    )
                    st.session_state.game_score += res["total_points"]
                    st.session_state.game_streak = res["new_streak"]
                    if st.session_state.game_streak > st.session_state.best_streak:
                        st.session_state.best_streak = st.session_state.game_streak

                    st.session_state[f"{current_cat}_lesson"] = res
                    st.session_state[f"{current_cat}_round_history"].append(res)
                    st.session_state.scorecard_history.append(res)
                    st.rerun()

            with col_act3:
                if st.button("🔴 Report Threat", use_container_width=True, type="primary"):
                    elapsed = time.time() - st.session_state[f"{current_cat}_card_start_time"]
                    res = game_logic.evaluate_decision(
                        current_scenario, "Report Threat", elapsed, st.session_state.game_streak, curr_diff
                    )
                    st.session_state.game_score += res["total_points"]
                    st.session_state.game_streak = res["new_streak"]
                    if st.session_state.game_streak > st.session_state.best_streak:
                        st.session_state.best_streak = st.session_state.game_streak
                    if not res["is_correct"]:
                        st.session_state.safety_lives = max(0, st.session_state.safety_lives - 1)

                    st.session_state[f"{current_cat}_lesson"] = res
                    st.session_state[f"{current_cat}_round_history"].append(res)
                    st.session_state.scorecard_history.append(res)
                    st.rerun()

        # ---------------- IMMEDIATE SOLUTION & EXPLANATION CARD ----------------
        else:
            lesson = st.session_state[f"{current_cat}_lesson"]
            scen = lesson["scenario"]

            is_correct = lesson["is_correct"]
            is_timeout = lesson.get("is_timeout", False)

            if is_timeout:
                banner_cls = "lesson-banner-wrong"
                verdict_text = "❌ Timed Out! (0 pts)"
            elif is_correct:
                banner_cls = "lesson-banner-correct"
                verdict_text = f"✅ Correct (+{lesson['total_points']} pts)"
            else:
                banner_cls = "lesson-banner-wrong"
                verdict_text = f"❌ Incorrect (0 pts)"

            nature_badge = (
                '<span class="badge-threat">CYBER THREAT</span>'
                if scen["is_threat"]
                else '<span class="badge-safe">LEGITIMATE / SAFE</span>'
            )

            bonus_details = []
            if lesson.get("speed_bonus", 0) > 0:
                bonus_details.append(f"+{lesson['speed_bonus']} speed bonus")
            if lesson.get("streak_bonus", 0) > 0:
                bonus_details.append(f"🔥 {lesson['streak_bonus']} streak bonus")
            bonus_str = f"({', '.join(bonus_details)})" if bonus_details else ""

            st.markdown(f"""
            <div class="lesson-card">
                <div class="{banner_cls}">
                    <span>{verdict_text} {bonus_str} — Your action: <b>{lesson['user_decision']}</b></span>
                    <span>{nature_badge}</span>
                </div>
                <div style="font-size:0.95rem; margin-bottom:12px; color:#0F172A;">
                    <b>Classification:</b> <b style="color:#0F172A;">{scen['threat_type']}</b>
                </div>
                <div class="lesson-title">💡 Solution & Core Takeaway:</div>
                <div style="font-size:0.95rem; color:#0F172A; line-height:1.6; font-weight:500;">
                    {scen['what_this_means']}
                </div>
                <div class="lesson-title">🔍 Key Forensic Clues to Spot:</div>
                <ul style="color:#0F172A; font-size:0.92rem; line-height:1.6; margin-top:4px;">
                    {''.join([f'<li style="color:#0F172A !important;"><b>{clue}</b></li>' for clue in scen['clues_to_spot']])}
                </ul>
                <div class="lesson-title">🛡️ How to Stay Safe:</div>
                <div class="lesson-habit-box">
                    👉 {scen['how_to_stay_safe']}
                </div>
            </div>
            """, unsafe_allow_html=True)

            # Next scenario button
            is_last = (idx + 1 >= total_cards)
            next_btn_text = "View Round Results →" if is_last else "Next Scenario →"

            if st.button(next_btn_text, type="primary", use_container_width=True):
                if not is_last:
                    st.session_state[f"{current_cat}_index"] += 1
                    st.session_state[f"{current_cat}_lesson"] = None
                    st.session_state[f"{current_cat}_card_start_time"] = time.time()
                else:
                    st.session_state[f"{current_cat}_state"] = "round_summary"
                st.rerun()

    # --------------------------------------------------------------------------
    # STATE 3: ROUND COMPLETE SUMMARY & PROGRESSION (EASY -> MEDIUM -> HARD)
    # --------------------------------------------------------------------------
    elif curr_state == "round_summary":
        r_hist = st.session_state[f"{current_cat}_round_history"]
        r_total = len(r_hist)
        r_correct = sum(1 for item in r_hist if item["is_correct"])
        r_acc = int((r_correct / r_total) * 100) if r_total > 0 else 0
        r_points = sum(item["total_points"] for item in r_hist)
        r_avg_time = round(sum(item["elapsed_seconds"] for item in r_hist) / r_total, 1) if r_total > 0 else 0.0

        # Next difficulty logic
        progression_map = {
            "Easy": "Medium",
            "Medium": "Hard",
            "Hard": "Completed"
        }
        next_diff = progression_map.get(curr_diff, "Completed")

        st.markdown(f"""
        <div class="scenario-card" style="text-align:center; padding:32px 24px;">
            <div style="font-size:2.8rem; margin-bottom:8px;">🏆</div>
            <h2 style="font-weight:800; color:#0F172A; margin-bottom:6px;">
                {curr_diff} Round Complete!
            </h2>
            <p style="color:#334155; font-size:1.05rem; max-width:600px; margin:0 auto 20px auto;">
                You triaged all 10 scenarios in the <b>{curr_diff}</b> tier. Review your round performance:
            </p>
            <div style="display:flex; justify-content:center; gap:32px; margin-bottom:24px;">
                <div><span class="hud-label">Accuracy</span><br><b style="font-size:1.8rem; color:#059669;">{r_acc}%</b></div>
                <div><span class="hud-label">Points Earned</span><br><b style="font-size:1.8rem; color:#2563EB;">+{r_points} pts</b></div>
                <div><span class="hud-label">Avg. Reaction</span><br><b style="font-size:1.8rem; color:#0F172A;">{r_avg_time}s</b></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        col_prog1, col_prog2 = st.columns(2)
        with col_prog1:
            if next_diff != "Completed":
                if st.button(f"Unlock & Start Next Round: {next_diff} Tier →", type="primary", use_container_width=True):
                    start_new_round(current_cat, next_diff)
                    st.rerun()
            else:
                st.success("🎉 You have mastered all 3 difficulty tiers (Easy → Medium → Hard) in this section!")
                if st.button(f"🔁 Replay Hard Tier Round", type="primary", use_container_width=True):
                    start_new_round(current_cat, "Hard")
                    st.rerun()

        with col_prog2:
            if st.button(f"🔁 Replay Current {curr_diff} Round", type="secondary", use_container_width=True):
                start_new_round(current_cat, curr_diff)
                st.rerun()


# ==============================================================================
# VIEW 4: YOUR SAFETY SCORECARD (ANALYTICS, RADAR & REPORT EXPORT)
# ==============================================================================

elif nav_choice == "4. Your Safety Scorecard":
    st.markdown("### 📊 Your Safety Scorecard")
    st.caption("Comprehensive performance analytics, 4-axis behavioral defense radar, and exportable personal readiness summary.")

    if judge_mode:
        score_val = demo_data["overall_score"]
        acc_val = demo_data["accuracy_pct"]
        time_val = demo_data["average_time_sec"]
        best_strk = demo_data["best_streak"]
        radar_metrics = demo_data["category_metrics"]
        history_list = demo_data["recent_history"]
    else:
        history_list = st.session_state.scorecard_history
        total_evals = len(history_list)
        correct_evals = sum(1 for h in history_list if h["is_correct"])
        acc_val = int((correct_evals / total_evals * 100)) if total_evals > 0 else 0
        score_val = st.session_state.game_score
        avg_time = round(sum(h["elapsed_seconds"] for h in history_list) / total_evals, 1) if total_evals > 0 else 0.0
        time_val = avg_time
        best_strk = st.session_state.best_streak

        radar_metrics = {
            "Spot the Fake Link": min(100, max(40, 50 + acc_val // 2)),
            "Spot Safe vs. Urgent": min(100, max(35, 45 + (acc_val * 4) // 10)),
            "Chat Scam Defense": min(100, max(45, 55 + (acc_val * 4) // 10)),
            "Safe Downloads & Logins": min(100, max(40, 50 + acc_val // 2))
        }

    # Top Metric Banner
    top_c1, top_c2, top_c3, top_c4 = st.columns(4)
    with top_c1:
        st.markdown(f"""
        <div style="background-color:#FFFFFF; border:1px solid #CBD5E1; border-radius:10px; padding:16px; text-align:center;">
            <div class="hud-label">Total Points</div>
            <div class="hud-value" style="color:#2563EB;">{score_val}</div>
        </div>
        """, unsafe_allow_html=True)
    with top_c2:
        st.markdown(f"""
        <div style="background-color:#FFFFFF; border:1px solid #CBD5E1; border-radius:10px; padding:16px; text-align:center;">
            <div class="hud-label">Decision Accuracy</div>
            <div class="hud-value" style="color:#059669;">{acc_val}%</div>
        </div>
        """, unsafe_allow_html=True)
    with top_c3:
        st.markdown(f"""
        <div style="background-color:#FFFFFF; border:1px solid #CBD5E1; border-radius:10px; padding:16px; text-align:center;">
            <div class="hud-label">Avg. Reaction Time</div>
            <div class="hud-value">{time_val}s</div>
        </div>
        """, unsafe_allow_html=True)
    with top_c4:
        st.markdown(f"""
        <div style="background-color:#FFFFFF; border:1px solid #CBD5E1; border-radius:10px; padding:16px; text-align:center;">
            <div class="hud-label">Best Winning Streak</div>
            <div class="hud-value" style="color:#EA580C;">🔥 {best_strk}x</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ---------------- 4-AXIS PLOTLY RADAR CHART ----------------
    col_chart, col_bars = st.columns([1, 1])

    with col_chart:
        st.markdown("#### 🧭 4-Axis Cyber Safety Radar")
        cats = list(radar_metrics.keys())
        vals = list(radar_metrics.values())
        cats_closed = cats + [cats[0]]
        vals_closed = vals + [vals[0]]

        fig = go.Figure()

        fig.add_trace(go.Scatterpolar(
            r=[85, 85, 85, 85, 85],
            theta=cats_closed,
            fill='toself',
            name='Target Safety Standard',
            line=dict(color='rgba(100, 116, 139, 0.5)', dash='dash'),
            fillcolor='rgba(100, 116, 139, 0.08)'
        ))

        fig.add_trace(go.Scatterpolar(
            r=vals_closed,
            theta=cats_closed,
            fill='toself',
            name='Your Current Readiness',
            line=dict(color='#2563EB', width=2.5),
            fillcolor='rgba(37, 99, 235, 0.25)'
        ))

        fig.update_layout(
            polar=dict(
                bgcolor="#FFFFFF",
                radialaxis=dict(
                    visible=True,
                    range=[0, 100],
                    gridcolor="#CBD5E1",
                    linecolor="#CBD5E1",
                    tickfont=dict(color="#334155", size=9)
                ),
                angularaxis=dict(
                    gridcolor="#CBD5E1",
                    linecolor="#CBD5E1",
                    tickfont=dict(color="#0F172A", size=10, family="Inter", weight="bold")
                )
            ),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=40, r=40, t=30, b=30),
            height=340,
            showlegend=True,
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=-0.25,
                xanchor="center",
                x=0.5,
                font=dict(color="#334155", size=10)
            )
        )
        st.plotly_chart(fig, use_container_width=True)

    with col_bars:
        st.markdown("#### 📋 Core Defensive Skill Breakdown")
        for m_name, m_score in radar_metrics.items():
            st.write(f"**{m_name}:** `{m_score}/100`")
            st.progress(m_score / 100.0)

        st.caption("Skills dynamically adjust across progressive tiers: identifying deceptive URLs, resisting urgent pressure, refusing sensitive token leaks, and checking executable extensions.")

    # ---------------- SESSION AUDIT TABLE ----------------
    st.markdown("#### 📜 Incident Response Audit Log")
    if judge_mode:
        df = pd.DataFrame(history_list)
        st.dataframe(df, use_container_width=True)
    elif history_list:
        table_rows = []
        for item in history_list:
            sc = item["scenario"]
            table_rows.append({
                "Scenario Title": sc["title"],
                "Difficulty": sc.get("difficulty", "Easy"),
                "True Nature": "Real Threat" if sc["is_threat"] else "Genuine / Safe",
                "Your Action": item["user_decision"],
                "Verdict": "Correct" if item["is_correct"] else "Incorrect",
                "Points Earned": f"+{item['total_points']} pts",
                "Reaction Time": f"{item['elapsed_seconds']}s"
            })
        st.dataframe(pd.DataFrame(table_rows), use_container_width=True)
    else:
        st.info("No decisions logged in this session yet. Complete scenarios in any of the 3 activities above to view your audit log!")

    # ---------------- EXPORT REPORT ----------------
    st.markdown("---")
    st.markdown("#### 📥 Export Personal Cyber Safety Summary")
    st.caption("Download a clean, structured readiness report for institutional security training or hackathon judging.")

    report_md = f"""# InboxZero: Personal Cyber Safety Assessment Summary

**Report Date:** {datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}  
**Target Profile:** {st.session_state.persona}  
**Training Program:** InboxZero Real-World Threat Trainer (Hackathon 2026)  

---

## 1. Executive Summary
- **Overall Training Score:** {score_val} Points
- **Decision Accuracy:** {acc_val}%
- **Average Decision Reaction Time:** {time_val} Seconds
- **Longest Winning Streak:** {best_strk} Consecutive Correct Actions

## 2. 4-Axis Defensive Skill Telemetry
| Competency Axis | Score (0-100) | Benchmark Target | Evaluation |
| :--- | :--- | :--- | :--- |
| **Spot the Fake Link** | {radar_metrics['Spot the Fake Link']} | 85 | {"Achieved" if radar_metrics['Spot the Fake Link'] >= 85 else "Needs Attention"} |
| **Spot Safe vs. Urgent** | {radar_metrics['Spot Safe vs. Urgent']} | 85 | {"Achieved" if radar_metrics['Spot Safe vs. Urgent'] >= 85 else "Needs Attention"} |
| **Chat Scam Defense** | {radar_metrics['Chat Scam Defense']} | 85 | {"Achieved" if radar_metrics['Chat Scam Defense'] >= 85 else "Needs Attention"} |
| **Safe Downloads & Logins** | {radar_metrics['Safe Downloads & Logins']} | 85 | {"Achieved" if radar_metrics['Safe Downloads & Logins'] >= 85 else "Needs Attention"} |

## 3. High-Priority Personal Safety Habits
1. **The Root Domain Rule:** Always parse URLs backward from the first single slash ('/'). Subdomains like `google.com.security-checkup.in` belong to `security-checkup.in`, NOT Google.
2. **The UPI Flow Rule:** Entering your UPI PIN is only required to **SEND** money. You never need to enter your UPI PIN to receive a scholarship, payment, or refund.
3. **The Out-of-Band Call Rule:** If a boss, colleague, or relative messages from a new number or begs for urgent funds, call their pre-existing known phone number directly before taking action.
4. **The Extension Check:** Never open downloaded files ending in `.exe`, `.bat`, or `.scr` disguised as documents (`file.pdf.exe`).

---
*Generated by InboxZero: Real-World Threat Trainer • 100% Offline Progressive Cybersecurity Training*
"""

    st.download_button(
        label="📄 Download Personal Safety Summary (.md)",
        data=report_md,
        file_name=f"InboxZero_Safety_Report_{st.session_state.persona.replace(' ', '_')}.md",
        mime="text/markdown",
        use_container_width=True
    )

# Footer
st.markdown("<br><hr style='border-color:#CBD5E1;'><div style='text-align:center; color:#334155; font-size:0.8rem; font-weight:600;'>InboxZero: Real-World Threat Trainer • Built for Hackathon: Cybersecurity & Digital Safety</div>", unsafe_allow_html=True)
