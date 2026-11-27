"""
build_handbook.py - Generates an elaborate, multi-page beginner-friendly handbook
and presentation guide in Microsoft Word (.docx) and exports it as a pristine PDF.

Tailored for high-school level beginners with intermediate Python skills
explaining cybersecurity concepts, algorithms, and hackathon presentation tips.
"""

import os
import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls
import win32com.client

# ==============================================================================
# COLOR PALETTE DEFINITIONS
# ==============================================================================

COLOR_PRIMARY = RGBColor(30, 58, 138)     # Navy Blue (#1E3A8A)
COLOR_SECONDARY = RGBColor(37, 99, 235)   # Royal Blue (#2563EB)
COLOR_TEXT_MAIN = RGBColor(15, 23, 42)    # Deep Slate (#0F172A)
COLOR_TEXT_MUTED = RGBColor(71, 85, 105)  # Muted Slate (#475569)
COLOR_SAFE = RGBColor(5, 150, 105)        # Emerald (#059669)
COLOR_THREAT = RGBColor(220, 38, 38)      # Crimson (#DC2626)

HEX_LIGHT_BG = "F1F5F9"
HEX_WHITE = "FFFFFF"
HEX_PRIMARY_LIGHT = "EFF6FF"
HEX_BORDER = "CBD5E1"
HEX_SAFE_BG = "DCFCE7"
HEX_THREAT_BG = "FEE2E2"

def set_cell_background(cell, hex_color: str):
    """Sets background color of a Word table cell."""
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tc_pr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    """Sets internal padding for a table cell."""
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tc_pr.append(tc_mar)

def add_callout_box(doc, title: str, text: str, border_hex="2563EB", bg_hex="EFF6FF"):
    """Adds a stylish callout/tip box with a colored left border."""
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_background(cell, bg_hex)
    set_cell_margins(cell, top=140, bottom=140, left=200, right=200)
    
    # Left border only
    tc_pr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:left w:val="single" w:sz="36" w:space="0" w:color="{border_hex}"/>'
        f'<w:top w:val="none"/>'
        f'<w:right w:val="none"/>'
        f'<w:bottom w:val="none"/>'
        f'</w:tcBorders>'
    )
    tc_pr.append(borders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    run_title = p.add_run(f"📌 {title}\n")
    run_title.bold = True
    run_title.font.name = "Segoe UI"
    run_title.font.size = Pt(10.5)
    run_title.font.color.rgb = COLOR_PRIMARY
    
    run_text = p.add_run(text)
    run_text.font.name = "Segoe UI"
    run_text.font.size = Pt(9.5)
    run_text.font.color.rgb = COLOR_TEXT_MAIN
    
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def format_heading(heading, font_size, color, space_before=14, space_after=6):
    """Customizes standard Word headings."""
    heading.paragraph_format.space_before = Pt(space_before)
    heading.paragraph_format.space_after = Pt(space_after)
    heading.paragraph_format.keep_with_next = True
    for r in heading.runs:
        r.font.name = "Segoe UI"
        r.font.size = Pt(font_size)
        r.font.color.rgb = color
        r.bold = True

def add_styled_table(doc, headers: list, data: list, col_widths: list = None):
    """Adds a modern striped table with headers."""
    tbl = doc.add_table(rows=len(data) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False

    # Header Row
    hdr_cells = tbl.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].text = title
        set_cell_background(hdr_cells[i], "1E3A8A")
        set_cell_margins(hdr_cells[i], top=120, bottom=120, left=140, right=140)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        for r in p.runs:
            r.font.name = "Segoe UI"
            r.font.size = Pt(9.5)
            r.font.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)

    # Data Rows
    for r_idx, row_values in enumerate(data):
        row_cells = tbl.rows[r_idx + 1].cells
        bg_col = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_values):
            row_cells[c_idx].text = str(val)
            set_cell_background(row_cells[c_idx], bg_col)
            set_cell_margins(row_cells[c_idx], top=80, bottom=80, left=140, right=140)
            p = row_cells[c_idx].paragraphs[0]
            for r in p.runs:
                r.font.name = "Segoe UI"
                r.font.size = Pt(9)
                r.font.color.rgb = COLOR_TEXT_MAIN

    if col_widths:
        for row in tbl.rows:
            for idx, width in enumerate(col_widths):
                row.cells[idx].width = Inches(width)

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

# ==============================================================================
# MAIN DOCUMENT GENERATOR
# ==============================================================================

def generate_handbook():
    doc = docx.Document()
    
    # Page setup: Standard Letter, 0.8 inch margins
    sections = doc.sections
    for s in sections:
        s.top_margin = Inches(0.8)
        s.bottom_margin = Inches(0.8)
        s.left_margin = Inches(0.8)
        s.right_margin = Inches(0.8)

    # Document Header & Footer
    header = doc.sections[0].header
    hp = header.paragraphs[0]
    hp.text = "InboxZero: Real-World Threat Trainer — Complete Student & Pitch Handbook"
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hp.runs[0].font.size = Pt(8)
    hp.runs[0].font.color.rgb = COLOR_TEXT_MUTED

    footer = doc.sections[0].footer
    fp = footer.paragraphs[0]
    fp.text = "AURA-X 2026 | Theme 5: Cybersecurity & Digital Safety | Project Documentation"
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fp.runs[0].font.size = Pt(8)
    fp.runs[0].font.color.rgb = COLOR_TEXT_MUTED

    # --------------------------------------------------------------------------
    # COVER / TITLE BLOCK
    # --------------------------------------------------------------------------
    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(20)
    p_title.paragraph_format.space_after = Pt(4)
    run_main_title = p_title.add_run("InboxZero: Real-World Threat Trainer\n")
    run_main_title.bold = True
    run_main_title.font.name = "Segoe UI"
    run_main_title.font.size = Pt(26)
    run_main_title.font.color.rgb = COLOR_PRIMARY

    run_sub = p_title.add_run("The High-School Beginner's Master Guide to Cybersecurity, Algorithms, and Hackathon Presentation")
    run_sub.font.name = "Segoe UI"
    run_sub.font.size = Pt(13)
    run_sub.font.color.rgb = COLOR_SECONDARY

    # Metadata bar
    p_meta = doc.add_paragraph()
    p_meta.paragraph_format.space_after = Pt(18)
    r_meta = p_meta.add_run("Target Audience: Students & Beginners | Coding Level: Intermediate Python | Event: AURA-X 2026")
    r_meta.font.size = Pt(9.5)
    r_meta.font.italic = True
    r_meta.font.color.rgb = COLOR_TEXT_MUTED

    add_callout_box(
        doc,
        "Welcome to the Team! Why We Built This Handbook",
        "If you are in high school or new to computer science, cybersecurity can feel intimidating with strange acronyms like "
        "DKIM, OAuth, RATs, and Homoglyphs. Don't worry! This handbook is written specifically for you. We explain every concept "
        "using real-life analogies, break down the Python logic line-by-line, and teach you how to pitch the project so you can "
        "confidently impress judges and win hackathons.",
        border_hex="2563EB", bg_hex="EFF6FF"
    )

    # --------------------------------------------------------------------------
    # CHAPTER 1: THE STORY BEHIND INBOXZERO
    # --------------------------------------------------------------------------
    h1 = doc.add_heading("1. The Story Behind InboxZero: Why Traditional Training Fails", level=1)
    format_heading(h1, 16, COLOR_PRIMARY, space_before=16)

    doc.add_paragraph(
        "Every single day, thousands of smart people—students, corporate managers, grandparents, and even software engineers—lose "
        "their money, social accounts, and identities to cyber scams. In India alone, over ₹7,000 Crore was lost to digital fraud "
        "in the past year. But here is the secret that most people don't know:"
    )

    doc.add_paragraph(
        "👉 Hackers rarely 'hack' computers with movie-style glowing green terminals. They hack the HUMAN BRAIN."
    )

    doc.add_paragraph(
        "Think about traditional cybersecurity awareness in schools or offices. What do they usually give people? A boring 45-minute "
        "compliance video with multiple-choice questions like 'Is it safe to share your password? (A) Yes (B) No'. "
        "Everyone clicks 'No', passes the test, and then five minutes later falls for an urgent email claiming their exam hall ticket "
        "is cancelled or their electricity will be disconnected tonight!"
    )

    doc.add_paragraph(
        "Why does this happen? Because in real life, cyber attacks trigger fear, curiosity, greed, and artificial urgency. "
        "When adrenaline kicks in, logical thinking shuts down."
    )

    doc.add_paragraph(
        "That is why we created InboxZero. Instead of passive lectures, InboxZero is an interactive, gamified flight simulator "
        "for your digital life. It puts you in the pilot's seat with realistic emails, WhatsApp chats, UPI requests, and file downloads. "
        "You have a ticking countdown timer (25s, 20s, or 15s) and consecutive streak multipliers. If you hesitate or make a mistake, "
        "the simulator shows you an immediate forensic breakdown of the exact clues you missed."
    )

    add_callout_box(
        doc,
        "The Architectural Masterstroke: 100% Offline & Zero-API",
        "Many hackathon teams try to call external LLMs like ChatGPT or Gemini in the middle of a live demo. During a hackathon, "
        "Wi-Fi networks lag, rate limits trigger, and APIs crash. InboxZero is engineered to be 100% offline-first. Our 63+ scenarios, "
        "forensic indicators, and scoring logic are baked directly into clean Python datasets. It runs instantaneously, with zero latency, "
        "zero API cost, and 100% crash-proof reliability!",
        border_hex="059669", bg_hex="DCFCE7"
    )

    # --------------------------------------------------------------------------
    # CHAPTER 2: CYBERSECURITY 101 DE-MYSTIFIED
    # --------------------------------------------------------------------------
    h2 = doc.add_heading("2. Cybersecurity 101: Core Concepts Explained in Plain English", level=1)
    format_heading(h2, 16, COLOR_PRIMARY, space_before=16)

    doc.add_paragraph(
        "Let us explore the core attack techniques simulated in InboxZero, translated into everyday analogies you can easily explain to anyone."
    )

    # Concept A: Domains
    h2_a = doc.add_heading("Concept 2.1: The Anatomy of a Web Domain (The House Address Analogy)", level=2)
    format_heading(h2_a, 13, COLOR_SECONDARY, space_before=10)

    doc.add_paragraph(
        "Imagine web addresses like postal mail. If you want to send mail to Buckingham Palace, you write 'Buckingham Palace, London'. "
        "You wouldn't send it to 'London, Buckingham Palace Hotel, Las Vegas'!"
    )

    doc.add_paragraph(
        "In a web address (URL), you must always read BACKWARD from the first single forward slash ('/'). The word right before that slash "
        "is the true owner (the Root Domain)."
    )

    domain_data = [
        ["Example Address", "What It Looks Like", "Who Actually Owns It?", "Verdict"],
        ["https://accounts.google.com/signin", "Google Login", "google.com", "✅ Authentic Google"],
        ["https://google.com.security-login.net/auth", "Looks like Google", "security-login.net", "❌ Malicious Attacker"],
        ["https://sbi.co.in/portal", "State Bank of India", "sbi.co.in", "✅ Authentic SBI"],
        ["https://sbi-yono-kyc.online/login", "Looks like SBI YONO", "sbi-yono-kyc.online", "❌ Fake Scammer Domain"]
    ]
    add_styled_table(doc, domain_data[0], domain_data[1:], [2.2, 1.4, 1.4, 1.5])

    doc.add_paragraph(
        "Rule to remember: Anyone in the world can create a subdomain called 'google.com' on their own website. "
        "Always look at the ROOT domain right before the first slash!"
    )

    # Concept B: Typosquatting & Homoglyphs
    h2_b = doc.add_heading("Concept 2.2: Typosquatting & Visual Homoglyphs (The Sneaky Twin Trick)", level=2)
    format_heading(h2_b, 13, COLOR_SECONDARY, space_before=10)

    doc.add_paragraph(
        "Typosquatting happens when attackers register domains with tiny spelling mistakes that your eyes naturally skip over:\n"
        "• Replacing letter 'l' with numeral '1': paypa1-support.com instead of paypal.com\n"
        "• Replacing letter 'o' with numeral '0': g00gle.com instead of google.com"
    )

    doc.add_paragraph(
        "An even sneakier attack is the Homoglyph / Typography attack. In standard fonts like Arial or Calibri, the letters 'r' and 'n' "
        "placed next to each other ('rn') look virtually indistinguishable from the letter 'm':\n"
        "• Fake: rnicrosoft.com (r + n)\n"
        "• Real: microsoft.com (m)\n"
        "InboxZero features this exact scenario in the Hard difficulty tier to test whether players inspect addresses character-by-character!"
    )

    # Concept C: Email Authentication
    h2_c = doc.add_heading("Concept 2.3: Email Authentication (SPF, DKIM, DMARC)", level=2)
    format_heading(h2_c, 13, COLOR_SECONDARY, space_before=10)

    doc.add_paragraph(
        "Did you know that by default, the original email protocols created in the 1980s had no security? Anyone could send an email "
        "pretending to be 'ceo@apple.com' or 'principal@school.edu'. To fix this, the internet created three security shields:"
    )

    doc.add_paragraph(
        "1. SPF (Sender Policy Framework) — The Guest List:\n"
        "A company publishes a public list of servers permitted to send mail for them. When an email arrives, your email provider checks: "
        "'Did this email come from an IP address on Google's guest list?' If not, it fails."
    )

    doc.add_paragraph(
        "2. DKIM (DomainKeys Identified Mail) — The Wax Seal:\n"
        "The sender stamps each outgoing email with a cryptographic digital signature. If an attacker tries to tamper with the text or link "
        "in transit, the digital seal breaks and the email is flagged."
    )

    doc.add_paragraph(
        "3. DMARC — The Bouncer's Orders:\n"
        "Tells the receiving mail server what to do if SPF or DKIM fails: 'Reject it outright (p=reject)' or 'Send to quarantine/spam'."
    )

    # Concept D: Financial Traps & UPI
    h2_d = doc.add_heading("Concept 2.4: The UPI Collect Reversal Scam", level=2)
    format_heading(h2_d, 13, COLOR_SECONDARY, space_before=10)

    doc.add_paragraph(
        "One of the most rampant scams in India and emerging markets targets digital payments (UPI / GPay / PhonePe). "
        "Scammers message students claiming they won a merit scholarship of ₹25,000, or message seniors claiming a refund. "
        "They send a link formatted like: upi://pay?pa=scammer@okaxis&am=1.00&tn=ScholarshipApproval"
    )

    doc.add_paragraph(
        "They tell the victim: 'Enter your UPI PIN to authenticate receiving your grant!'"
    )

    doc.add_paragraph(
        "🚨 THE GOLDEN RULE OF UPI:\n"
        "You NEVER, EVER need to enter your UPI PIN to RECEIVE money! Entering your UPI PIN is exclusively used to AUTHORIZE MONEY "
        "LEAVING YOUR ACCOUNT. The second you enter your PIN, you are transferring funds to the scammer."
    )

    # Concept E: MFA Fatigue & Relabeled Tokens
    h2_e = doc.add_heading("Concept 2.5: MFA Push Fatigue & Relabeled OTPs", level=2)
    format_heading(h2_e, 13, COLOR_SECONDARY, space_before=10)

    doc.add_paragraph(
        "Most people know that Two-Factor Authentication (2FA / MFA) protects their accounts. But how do hackers bypass it?\n\n"
        "1. MFA Push Fatigue: The attacker already obtained your password (from a data leak). They try logging in at 2:00 AM, triggering "
        "push notifications on your phone over and over. Then they message you on Slack posing as IT: 'We have an active breach, please hit "
        "Approve to terminate their session!' Half-asleep, the employee taps Approve—and lets the hacker in!\n\n"
        "2. Relabeled OTPs: The attacker initiates a password reset on your phone number. When the SMS arrives, the attacker calls you: "
        "'Hello, I am processing your order refund. Please read back the 6-digit Cancellation Code sent to your phone.' "
        "The victim reads it, thinking it is a refund code, when it was actually their password-reset OTP!"
    )

    # Concept F: Files and OAuth
    h2_f = doc.add_heading("Concept 2.6: Malicious Files & Illicit OAuth Permissions", level=2)
    format_heading(h2_f, 13, COLOR_SECONDARY, space_before=10)

    doc.add_paragraph(
        "1. Double Extension Traps: By default, Windows hides known file extensions. Attackers name a file 'Fee_Receipt.pdf.exe'. "
        "Windows hides the '.exe', so the student only sees 'Fee_Receipt.pdf' with a PDF icon! When clicked, it runs a password-stealing program.\n\n"
        "2. Macro Spreadsheets (.xlsm): Attackers send an Excel sheet with blurred tables saying: 'Document encrypted. Click Enable Content "
        "to view.' Clicking Enable Content runs embedded Visual Basic code (VBA) that downloads ransomware.\n\n"
        "3. Illicit OAuth Consent Grants: When you click 'Sign in with Google' on a third-party website, an app asks for permissions. "
        "A malicious app might request: 'Read and delete all your Gmail emails' (Mail.ReadWrite) and 'Access files anytime' (offline_access). "
        "If you click Allow, you didn't give them a password—you gave them a permanent master key that bypasses 2FA completely!"
    )

    # --------------------------------------------------------------------------
    # CHAPTER 3: SOFTWARE ARCHITECTURE & PYTHON CODE
    # --------------------------------------------------------------------------
    h3 = doc.add_heading("3. Software Architecture & The Python Algorithms", level=1)
    format_heading(h3, 16, COLOR_PRIMARY, space_before=16)

    doc.add_paragraph(
        "As intermediate Python students, you will love how InboxZero is built. It follows a clean separation of concerns: "
        "Data (`dataset.py`), Logic (`game_logic.py`), and User Interface (`app.py`). Let us examine each component."
    )

    # Architecture Table
    arch_data = [
        ["File", "Role in System", "Key Responsibilities"],
        ["dataset.py", "Static Knowledge Base", "Stores 63+ scenarios across 3 tiers and 3 activities in structured Python dictionaries."],
        ["game_logic.py", "Algorithmic Brain", "10-card balanced sampling, dynamic speed scoring, streak calculation, and timeout logic."],
        ["app.py", "Streamlit Reactive UI", "Session state machine, live timer via @st.fragment, high-contrast CSS, and Plotly charts."],
        [".streamlit/config.toml", "Theme Enforcement", "Locks native light mode (#F1F5F9 canvas, #FFFFFF cards, #0F172A text)."]
    ]
    add_styled_table(doc, arch_data[0], arch_data[1:], [1.4, 1.8, 3.3])

    h3_a = doc.add_heading("3.1 The 10-Card Deck Sampling Algorithm (`game_logic.py`)", level=2)
    format_heading(h3_a, 13, COLOR_SECONDARY, space_before=10)

    doc.add_paragraph(
        "How do we ensure that every 10-question round is unique, challenging, and fair? Here is the exact algorithmic strategy:\n\n"
        "1. Primary Filtering: First, we filter `SCENARIOS` by the user's selected category (`inbox`, `chat`, or `files_oauth`) "
        "and their current difficulty tier (`Easy`, `Medium`, or `Hard`).\n"
        "2. Balanced Partitioning: We split the matching candidates into two lists: `threats` (where `is_threat == True`) and "
        "`safe_items` (where `is_threat == False`).\n"
        "3. Equal Quota Sampling: We use Python's `random.sample()` to draw up to 5 threats and 5 safe items. "
        "This guarantees the player cannot simply click 'Report Threat' every time and get 100%!\n"
        "4. Deduplication & Fallback: If a specific tier has fewer than 10 candidates, we pull from adjacent tiers in the same section, "
        "ensuring no scenario is ever repeated twice in the same round.\n"
        "5. Final Shuffle: We call `random.shuffle()` on the combined 10 cards so the sequence of safe vs. threat is completely unpredictable."
    )

    h3_b = doc.add_heading("3.2 The Dynamic Scoring & Streak Multiplier Formula", level=2)
    format_heading(h3_b, 13, COLOR_SECONDARY, space_before=10)

    doc.add_paragraph(
        "InboxZero rewards both ACCURACY and SPEED. Here is how points are calculated in `evaluate_decision()`:"
    )

    doc.add_paragraph(
        "• Base Points: Answering correctly awards +100 Base Points. (Choosing 'Verify First' on a legitimate notice awards +60 partial points "
        "because healthy caution is better than reckless trust!).\n"
        "• Speed Bonus: If you answer quickly, you earn bonus points scaled to the round's difficulty:\n"
        "   - Easy Round (25s timer): Answer < 8s -> +50 pts | < 15s -> +25 pts | < 20s -> +10 pts\n"
        "   - Medium Round (20s timer): Answer < 6s -> +50 pts | < 12s -> +25 pts | < 16s -> +10 pts\n"
        "   - Hard Round (15s timer): Answer < 5s -> +50 pts | < 9s -> +25 pts | < 12s -> +10 pts\n"
        "• Streak Multipliers: Getting consecutive answers correct builds an active streak (`🔥 2x`, `🔥 3x`). "
        "Each streak level adds `(streak - 1) * 20` bonus points! A streak of 4 adds +60 bonus points on every correct card.\n"
        "• Error Penalty: Making a wrong decision or timing out resets your active streak to 0 and removes one of your 3 Safety Lives (❤️❤️❤️)."
    )

    h3_c = doc.add_heading("3.3 The Live Countdown Timer via `@st.fragment(run_every=1)`", level=2)
    format_heading(h3_c, 13, COLOR_SECONDARY, space_before=10)

    doc.add_paragraph(
        "Normally in Streamlit, when an app re-runs, the whole script executes from line 1 to the bottom. If you tried to build a 1-second "
        "timer using `time.sleep(1)` and `st.rerun()`, the entire web page would flicker, reset form inputs, and lag heavily."
    )

    doc.add_paragraph(
        "We solved this using Streamlit's cutting-edge `@st.fragment(run_every=1)` feature! A fragment isolates a small section of code. "
        "Streamlit refreshes ONLY the countdown timer pill every second without touching the rest of the page. Here is the logic:"
    )

    doc.add_paragraph(
        "```python\n"
        "@st.fragment(run_every=1)\n"
        "def render_live_timer():\n"
        "    if st.session_state[f'{cat}_lesson'] is None:\n"
        "        elapsed = time.time() - st.session_state[f'{cat}_card_start_time']\n"
        "        remaining = max(0, time_limit - int(elapsed))\n"
        "        if remaining <= 0:\n"
        "            # Trigger automated timeout and reveal learning lesson!\n"
        "            trigger_timeout()\n"
        "            st.rerun()\n"
        "        render_timer_pill(remaining)\n"
        "```\n"
        "When the user clicks an answer (or times out), the lesson card is populated, which immediately PAUSES the clock so the user can read "
        "the forensic explanation in peace without time pressure!"
    )

    # --------------------------------------------------------------------------
    # CHAPTER 4: SCENARIO SHOWCASE & FORENSIC BREAKDOWN
    # --------------------------------------------------------------------------
    h4 = doc.add_heading("4. Scenario Showcase: Comparing Threat vs. Safe Communications", level=1)
    format_heading(h4, 16, COLOR_PRIMARY, space_before=16)

    doc.add_paragraph(
        "Let us look at how scenarios escalate from Easy to Hard in InboxZero:"
    )

    # Scenario Showcase Table
    scen_showcase = [
        ["Tier", "Malicious Threat Example", "Genuine Safe Example", "Key Forensic Distinction"],
        [
            "Easy",
            "PayPal account locked email from 'service@paypa1-support.com' with generic 'Dear Customer'.",
            "Amazon delivery confirmation from 'auto-confirm@amazon.in' with real item name and no link demands.",
            "Obvious typosquatting (numeral 1 instead of l) vs. clean, authentic e-commerce notification."
        ],
        [
            "Medium",
            "HR Payroll email with spoofed display name but mismatched Reply-To 'payroll@workday-direct-support.net'.",
            "IT Helpdesk password reminder that explicitly contains NO clickable links and tells you to use Ctrl+Alt+Del.",
            "Inspecting the Reply-To header vs. recognizing legitimate corporate no-link security policy."
        ],
        [
            "Hard",
            "Google security checkup linking to 'accounts.google.com.security-checkup.in/auth'.",
            "AWS Root Account MFA removal security alert linking to 'console.aws.amazon.com' with valid DKIM.",
            "Deceptive subdomain parsing (security-checkup.in owns the link) vs. legitimate high-stakes security alert."
        ]
    ]
    add_styled_table(doc, scen_showcase[0], scen_showcase[1:], [1.0, 1.9, 1.8, 1.8])

    # --------------------------------------------------------------------------
    # CHAPTER 5: HACKATHON PRESENTATION & DEMO MASTERY
    # --------------------------------------------------------------------------
    h5 = doc.add_heading("5. Hackathon Presentation Mastery: How to Pitch and Win", level=1)
    format_heading(h5, 16, COLOR_PRIMARY, space_before=16)

    doc.add_paragraph(
        "Presenting a hackathon project is 50% technical excellence and 50% storytelling. Here is your battle-tested playbook."
    )

    h5_a = doc.add_heading("5.1 The 3-Minute Elevator Pitch Script", level=2)
    format_heading(h5_a, 13, COLOR_SECONDARY, space_before=10)

    add_callout_box(
        doc,
        "Minute 1: The Problem & Hook (30-45 Seconds)",
        "\"Judges, last year over 7,000 Crore rupees were stolen through digital fraud. But if you look closely at the data, "
        "hackers aren't breaking 256-bit encryption; they are exploiting human cognitive biases—urgency, authority, and fear. "
        "Current security awareness training consists of 45-minute passive compliance videos that people sleep through. "
        "We asked ourselves: What if learning cybersecurity felt like playing an arcade game where you actually build reflexes? "
        "Meet InboxZero: Real-World Threat Trainer.\"",
        border_hex="2563EB", bg_hex="EFF6FF"
    )

    add_callout_box(
        doc,
        "Minute 2: The Live Demo (60-75 Seconds)",
        "\"Notice our interface: clean, accessible, and high-contrast. We have three targeted personas: Students, Working Professionals, "
        "and Seniors. Let's start an Inbox Triage round on Medium difficulty.\n\n"
        "[Action: Click '▶ Start Medium Round']\n\n"
        "Look at this email: The display name says 'Workday Payroll', but watch what happens when we inspect the headers: "
        "The Reply-To goes to an unauthorized domain, and the countdown timer is ticking down from 20 seconds. "
        "We click 'Report Threat'—boom! +175 points with a speed bonus, and an immediate forensic breakdown explaining what to look for next time!\n\n"
        "[Action: Click 'Your Safety Scorecard']\n\n"
        "At the end of the session, our 4-axis Plotly radar chart measures link inspection, urgency resistance, and credential hygiene, "
        "generating an exportable executive report for institutional audits.\"",
        border_hex="059669", bg_hex="DCFCE7"
    )

    add_callout_box(
        doc,
        "Minute 3: The Architecture & Impact (45 Seconds)",
        "\"Technically, InboxZero is engineered to be 100% offline-first. While other apps crash when internet lags or API keys expire, "
        "our 63+ scenarios, scoring algorithms, and live timer fragments run natively in pure Python. It is instant, scalable, and ready "
        "for schools, universities, and enterprises on day one. Thank you, and we welcome your questions!\"",
        border_hex="1E3A8A", bg_hex="F1F5F9"
    )

    h5_b = doc.add_heading("5.2 How to Answer Tough Judge Questions", level=2)
    format_heading(h5_b, 13, COLOR_SECONDARY, space_before=10)

    qa_data = [
        [
            "Judge Question",
            "Why They Ask It",
            "Your Winning Answer"
        ],
        [
            "\"Why didn't you use an LLM like ChatGPT or Gemini to generate scenarios?\"",
            "They want to see if you thought about real-world engineering trade-offs.",
            "\"We intentionally chose an offline-first architecture for three reasons: 1) Determinism & Safety: LLMs hallucinate inaccurate security advice or write poorly formed email headers. 2) Zero Latency: In a speed-scoring trainer, a 4-second LLM delay breaks game flow. 3) Offline Reliability: InboxZero runs anywhere—including air-gapped defense computers and rural school labs with zero internet!\""
        ],
        [
            "\"Won't users just memorize the 10 scenarios?\"",
            "They are testing long-term educational retention.",
            "\"We built a bank of 63+ scenarios balanced across 3 progressive tiers. Each 10-card round is randomly sampled without replacement, mixing safe communications and real threats. Furthermore, the dataset is purely modular: an organization can drop in a new JSON or CSV file of localized internal scenarios in minutes.\""
        ],
        [
            "\"How do you score safe items vs. threats?\"",
            "They want to know if the scoring formula has depth.",
            "\"We reward both accuracy and speed. But crucially, if a player flags a real, urgent corporate notice as a threat, they lose points for a 'False Positive'. In cybersecurity, blocking legitimate business communications can be just as costly as letting an attack through!\""
        ]
    ]
    add_styled_table(doc, qa_data[0], qa_data[1:], [1.6, 1.4, 3.5])

    # --------------------------------------------------------------------------
    # CHAPTER 6: BEGINNER'S GLOSSARY (CHEAT SHEET)
    # --------------------------------------------------------------------------
    h6 = doc.add_heading("6. Beginner's Cybersecurity Glossary (Quick Reference)", level=1)
    format_heading(h6, 16, COLOR_PRIMARY, space_before=16)

    glossary = [
        ["Term", "What It Means in 1 Sentence", "Real-World Example"],
        ["Phishing", "Deceptive emails designed to steal passwords or credit cards by pretending to be trusted companies.", "Fake email from 'Netflix' asking you to update your card."],
        ["Smishing", "Phishing conducted via SMS text messages.", "Text message claiming your bank account is blocked due to KYC."],
        ["Typosquatting", "Registering misspelled variations of popular domains to trick hurried users.", "Registering 'paypa1.com' with the number 1 instead of 'paypal.com'."],
        ["Homoglyph Attack", "Using identical-looking characters from different alphabets or fonts to fool eyes.", "Using 'rn' (r followed by n) to look like 'm' (rnicrosoft.com)."],
        ["Root Domain", "The actual registered owner name located immediately before the first single slash in a URL.", "In 'login.bank.com.scam.net/auth', the root domain is 'scam.net'."],
        ["SPF / DKIM", "Cryptographic email protocols proving an email was sent by the real domain owner without tampering.", "Google verifying that an email genuinely came from Amazon's mail server."],
        ["MFA Push Fatigue", "Spamming a user's phone with 2FA approval prompts until they accidentally hit Accept.", "Attacker triggering 20 notifications at 3 AM so the victim approves to silence it."],
        ["OAuth Scopes", "Specific permissions requested by a web app to access your cloud account data.", "An app asking to 'read and delete all emails' instead of just basic profile info."],
        ["RAT", "Remote Access Trojan: Software allowing an attacker to control your screen and mouse.", "Scammers tricking seniors into installing AnyDesk during fake police calls."],
        ["HTML Smuggling", "Hiding executable malware inside JavaScript web blobs to bypass email security scanners.", "An email containing 'invoice.html' that drops a virus when opened in Chrome."]
    ]
    add_styled_table(doc, glossary[0], glossary[1:], [1.4, 2.8, 2.3])

    # Save Word Document
    docx_path = os.path.abspath("InboxZero_Beginners_Guide_and_Pitch_Handbook.docx")
    pdf_path = os.path.abspath("InboxZero_Beginners_Guide_and_Pitch_Handbook.pdf")
    doc.save(docx_path)
    print(f"✅ Word document generated: {docx_path}")

    # Convert to PDF via MS Word COM
    try:
        word = win32com.client.Dispatch("Word.Application")
        word.Visible = False
        doc_in = word.Documents.Open(docx_path)
        # FileFormat=17 represents wdFormatPDF
        doc_in.SaveAs(pdf_path, FileFormat=17)
        doc_in.Close()
        word.Quit()
        print(f"✅ Pristine PDF successfully created: {pdf_path}")
        print(f"   Size: {os.path.getsize(pdf_path):,} bytes")
    except Exception as e:
        print(f"❌ Error during Word COM export: {e}")
        sys.exit(1)

if __name__ == "__main__":
    generate_handbook()
