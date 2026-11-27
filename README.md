# InboxZero: Real-World Threat Trainer 🛡️

> **Hackathon Event:** AURA-X 2026  
> **Theme 5:** Cybersecurity & Digital Safety  
> **Problem Statement:** Security Awareness Simulator  
> **Architecture:** 100% Offline-Capable • Zero-API Dependencies • Production-Ready  
> **Tech Stack:** Python 3.10+, Streamlit, Plotly, Pandas  

---

## 📌 Overview

**InboxZero: Real-World Threat Trainer** is an interactive, gamified cybersecurity training simulator built for **AURA-X 2026**. Designed to bridge the gap between theoretical security awareness and fast-paced digital decision-making, InboxZero immerses users in authentic communications—evaluating real emails, SMS alerts, UPI payment collects, workplace chats, and cloud app permissions.

Unlike conventional simulators that rely on slow, fragile external LLM API calls, InboxZero runs **100% offline with zero external network dependencies**, delivering instantaneous feedback, crash-proof reliability, and consistent training benchmarks.

---

## ⚡ Core Highlights & Gameplay Features

### 1. 3-Tier Progressive Difficulty Loop (`Easy` ➔ `Medium` ➔ `Hard`)
Each training activity features an explicit briefing start screen and logically escalating subtlety:
- **Round 1 (Easy):** 25-second countdown per scenario. Focuses on obvious red flags (typosquatted domains like `paypa1-support.com`, crude `.pdf.exe` double extensions, foreign lottery scams) contrasted against verified order receipts and official college timetables.
- **Round 2 (Medium):** 20-second countdown per scenario. Focuses on contextual pretexting (mismatched `Reply-To` headers, deceptive UPI collect requests, IT emergency MFA push approvals) contrasted against genuine bank fraud alerts without clickable links.
- **Round 3 (Hard):** 15-second countdown per scenario. Demands genuine critical analysis—deceptive subdomains (`accounts.google.com.security-checkup.in`), visual homoglyphs (`rnicrosoft.com` replacing `m` with `rn`), relabeled OTP extraction ("Order Cancellation Codes"), HTML smuggling archives, and genuine high-stakes false-positive tests.

### 2. Randomized 10-Scenario Rounds (Balanced 50/50 Safe vs. Threat)
- Rounds dynamically sample **10 unique scenarios** using `random.sample` from a curated offline bank of **63+ authentic scenarios**.
- Scenarios balance genuine communications against malicious threats, teaching players not to panic or falsely quarantine valid communications.

### 3. Live Countdown Timer with Auto-Timeout Mechanics
- Powered by Streamlit's `@st.fragment(run_every=1)` for smooth, client-side 1-second countdowns.
- High-contrast visual timer pills shift dynamically from Blue (`> 8s`) to Amber (`4s–8s`) and Pulsing Red (`< 4s`).
- **Timeout Protection:** If the timer reaches `0s`, the question automatically locks as **Timed Out (0 pts)** and immediately displays the learning card so no educational opportunity is lost.
- **Paused Clock During Learning:** Once an answer is submitted or times out, the clock stops completely so players can absorb forensic takeaways at their own pace.

### 4. Immediate "Why & How to Stay Safe" Learning Cards
After every single decision, a clear card breaks down:
- **Verdict & Points:** Base points (`+100 pts`), speed bonuses (`+50`, `+25`, or `+10 pts`), and active streak multipliers (`🔥 2x`, `🔥 3x`).
- **Solution & Core Takeaway:** Plain-English explanation of why the scenario was safe or a threat.
- **Key Forensic Clues:** Specific technical indicators (root domain structure, SPF/DKIM flags, or file signatures).
- **Practical Real-World Habit:** Actionable behavioral rules to apply immediately in daily life.

### 5. Multi-Persona Targeting
Tailors threat surfaces to the user's daily reality:
- **College Student:** Semester exam portals, hall ticket anomalies, scholarship UPI grants, and textbook downloads.
- **Working Professional:** HR payroll holds, executive CEO gift card requests, IT helpdesk MFA pushes, and cloud OAuth permissions.
- **Everyday User / Senior Citizen:** Bank KYC suspension notices, utility disconnection threats, relative medical emergency DMs, and parcel customs fees.

### 6. Your Safety Scorecard & Report Export
- **4-Axis Plotly Radar Chart:** Measures defense competency across *Spot the Fake Link*, *Spot Safe vs. Urgent*, *Chat Scam Defense*, and *Safe Downloads & Logins*.
- **Incident Audit Log:** Comprehensive session breakdown of every scenario, action, and reaction time.
- **Exportable Markdown Report:** Working download button producing a complete **Personal Cyber Safety Assessment Summary (.md)**.
- **Judge Quick-Demo Mode:** Sidebar toggle that instantly populates pre-computed benchmark telemetry for rapid hackathon judging.

---

## 🚀 How to Run Locally

### 1. Clone the Repository
```bash
git clone https://github.com/Laki-24/Gen-aura-.git
cd Gen-aura-
```

### 2. Install Dependencies
Ensure you have Python 3.10+ installed:
```bash
pip install -r requirements.txt
```

### 3. Launch the Application
```bash
streamlit run app.py
```
*(Alternative: `python -m streamlit run app.py`)*

The web app will automatically open in your default browser at `http://localhost:8501`.

---

## 📂 Project Structure

```
├── .streamlit/
│   └── config.toml        # Streamlit light mode & high-contrast theme configuration
├── app.py                 # Core Streamlit web app, custom CSS, state machine, and UI layout
├── dataset.py             # 63+ curated real-world attack & safe scenarios across 3 tiers
├── game_logic.py          # Scoring engine, streak multipliers, countdown limits, & deck sampler
├── requirements.txt       # Dependencies (streamlit, plotly, pandas)
├── test_suite.py          # Automated verification tests for sampling, scoring, & timeout
├── .gitignore             # Git ignore file (cache, virtualenvs, secrets)
└── README.md              # Project documentation and quickstart guide
```

---

## 🏆 Hackathon Evaluation Summary

| Requirement | Implementation in InboxZero |
| :--- | :--- |
| **Offline Reliability** | 100% local Python dataset (`dataset.py`) — zero API keys, zero rate limits, zero crashes |
| **Visual Accessibility** | Explicit WCAG AAA high-contrast styling (`#F1F5F9` canvas, `#FFFFFF` cards, `#0F172A` text) |
| **Gamification Depth** | 3 difficulty tiers, speed bonuses, consecutive streak multipliers, and 3 safety lives (`❤️❤️❤️`) |
| **Educational Impact** | Real-world forensic breakdown and actionable habits presented after every scenario |

*Built for AURA-X 2026 | Theme 5: Cybersecurity & Digital Safety*
