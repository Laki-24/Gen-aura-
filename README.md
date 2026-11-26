# InboxZero: Real-World Threat Trainer 🛡️

InboxZero is an interactive, gamified cybersecurity awareness simulator built in Python using Streamlit for hackathons. It trains users to spot real-world cyber threats through realistic, progressive difficulty rounds without relying on external LLMs or network APIs.

---

## 🚀 How to Run Locally

### 1. Install Dependencies
Make sure you have Python 3.10+ installed:
```bash
pip install -r requirements.txt
```

### 2. Launch the Application
Run the Streamlit app:
```bash
streamlit run app.py
```
*(Alternatively: `python -m streamlit run app.py`)*

The application will open in your browser at `http://localhost:8501`.

---

## ⚡ Key Features

- **100% Offline & Instant:** Operates entirely from a built-in scenario bank with zero external API calls or network latency.
- **3-Tier Progressive Difficulty:** Easy → Medium → Hard progression with 10 random scenarios per round.
- **Live Countdown Timer:** Per-scenario timers (25s Easy, 20s Medium, 15s Hard) with automatic timeout protection.
- **Immediate Learning Breakdown:** Instant conversational explanations after every choice explaining why the communication was safe or malicious.
- **4-Axis Cyber Safety Radar:** Performance telemetry tracking link inspection, urgency resistance, chat defense, and download security.
- **Judge Quick-Demo Mode:** Sidebar toggle that pre-populates sample benchmark telemetry for instant hackathon evaluation.

---

## 📂 Project Structure

```
├── .streamlit/
│   └── config.toml        # Streamlit light mode and color palette configuration
├── app.py                 # Main Streamlit application and UI layout
├── dataset.py             # 63+ curated real-world attack & safe scenarios
├── game_logic.py          # Scoring engine, streak multipliers, and deck sampler
├── requirements.txt       # Dependencies (streamlit, plotly, pandas)
├── test_suite.py          # Automated verification tests
└── .gitignore             # Ignored files and cache
```
