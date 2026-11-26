"""
scenarios.py - Offline Fallback Scenario Bank & Threat Intelligence Templates
CyberRange Lite: AI Security Awareness Simulator

Contains realistic, persona-specific cyber attack scenarios, forensic indicators,
and heuristic response evaluators. Ensures 100% functionality without internet
or external API keys.
"""

from typing import Dict, List, Any
import datetime

# ==============================================================================
# PERSONA DEFINITIONS & PROFILES
# ==============================================================================

PERSONAS: Dict[str, Dict[str, Any]] = {
    "College Student": {
        "icon": "🎓",
        "description": "Undergraduate student managing exam schedules, campus portals, UPI payments, and internship applications.",
        "common_vectors": ["Fake University Exam/Result Portals", "Scholarship / Stipend UPI Requests", "Pirated Academic Software / PDFs", "Fake Job/Internship Offers"],
        "vulnerability_bias": "Trust in campus authorities, urgent need for academic deadlines, peer recommendations, financial incentives.",
        "sample_target": "student.rohit22@campus-edu.ac.in",
    },
    "Corporate Employee": {
        "icon": "💼",
        "description": "Enterprise knowledge worker with access to corporate email, Slack/Teams, cloud drives, and internal tools.",
        "common_vectors": ["HR Payroll / Tax Review Prompts", "Executive Impersonation (CEO Urgent Gift Card / Wire)", "OAuth Consent Grants (Malicious Apps)", "IT Helpdesk MFA Reset / Password Expiry"],
        "vulnerability_bias": "Fear of corporate disciplinary action, authority compliance, busy calendar fatigue, fast-paced click habits.",
        "sample_target": "priya.nair@enterprise-global.corp",
    },
    "Senior Citizen": {
        "icon": "👵",
        "description": "Retired individual managing pension accounts, healthcare records, utility payments, and family communications.",
        "common_vectors": ["Urgent Bank KYC / Account Freezing", "Electricity / Gas Disconnection Warning", "Courier / India Post Customs Hold", "Technical Support / AnyDesk Remote Takeover"],
        "vulnerability_bias": "Fear of loss of essential utilities or pension, respect for law enforcement/bank staff, unfamiliarity with technical subtleties.",
        "sample_target": "mohan.verma1952@gmail.com",
    }
}

# ==============================================================================
# MODULE 1: PHISHING & SMISHING SCENARIO BANK
# ==============================================================================

PHISHING_SCENARIOS: List[Dict[str, Any]] = [
    # ------------------ College Student Scenarios ------------------
    {
        "id": "STU_001",
        "persona": "College Student",
        "type": "Email",
        "sender_name": "University Controller of Examinations",
        "from_address": "exam-portal@univ-academics-edu.in.net",
        "reply_to": "notifications-univ@gmail.com",
        "subject": "CRITICAL: Fall Semester Hall Ticket Discrepancy — Immediate Verification Required",
        "date_str": "Today, 08:42 AM",
        "message_body": (
            "Dear Student,\n\n"
            "During a routine audit of the Semester Examination database, an anomaly was detected in your "
            "admit card enrollment number. If this record is not verified within 4 hours, your hall ticket "
            "will be AUTOMATICALLY REVOKED and you will be barred from taking the upcoming End-Sem exams.\n\n"
            "Click the official portal link below to log in with your Student ID & OTP to confirm your seat:\n"
            "👉 http://verify-student-hallticket.edu.in.portal-auth.live/login?session_id=98231\n\n"
            "Regards,\nOffice of the Registrar (Academics)"
        ),
        "raw_url": "http://verify-student-hallticket.edu.in.portal-auth.live/login?session_id=98231",
        "spf_status": "FAIL (IP 194.26.29.112 not permitted for domain)",
        "dkim_status": "NONE (Message not cryptographically signed)",
        "dmarc_status": "FAIL (p=reject policy triggered)",
        "originating_ip": "194.26.29.112 (Saint Petersburg, RU)",
        "is_malicious": True,
        "psychological_trigger": "Artificial Urgency & Fear of Disqualification",
        "technical_iocs": [
            "Deceptive Subdomain: 'edu.in' placed in subdomain, actual top-level domain is 'portal-auth.live'",
            "Free generic Reply-To address ('notifications-univ@gmail.com') mismatches university domain",
            "Insecure HTTP protocol used instead of HTTPS for login portal",
            "SPF/DKIM/DMARC authentication completely failed"
        ],
        "sop": "1. Do NOT click the link. 2. Navigate directly to your college portal via your bookmarked URL. 3. Forward the raw email headers to your campus CERT / IT helpdesk."
    },
    {
        "id": "STU_002",
        "persona": "College Student",
        "type": "SMS / UPI",
        "sender_name": "DZ-NSPGOV",
        "from_address": "+91-98102-44129 (SMS Shortcode: DZ-NSPGOV)",
        "reply_to": "N/A",
        "subject": "National Scholarship Disbursement Pending (INR 25,000)",
        "date_str": "Today, 11:15 AM",
        "message_body": (
            "Govt of India Scholarship Portal: Congrats! Your Merit Scholarship of Rs. 25,000 has been sanctioned. "
            "To receive direct bank transfer immediately, authorize claim via UPI request on your GPay/PhonePe app: "
            "upi://pay?pa=govtsupport-funddisburse@okaxis&pn=NSP_Scholarship&am=1.00&tn=AuthCode_77218\n"
            "Note: Enter your UPI PIN to complete credit authorization within 30 mins."
        ),
        "raw_url": "upi://pay?pa=govtsupport-funddisburse@okaxis&pn=NSP_Scholarship&am=1.00&tn=AuthCode_77218",
        "spf_status": "N/A (SMS Protocol)",
        "dkim_status": "N/A",
        "dmarc_status": "N/A",
        "originating_ip": "Telecom Gateway SIM Box (+91-9810244129)",
        "is_malicious": True,
        "psychological_trigger": "Financial Greed / Entitlement & False Authority",
        "technical_iocs": [
            "UPI Mechanics Scam: Entering UPI PIN ALWAYS DEBITS money, never credits money",
            "Spoofed Sender Header trying to mimic Official National Scholarship Portal",
            "Personal VPA handle ('@okaxis') instead of an authenticated merchant gateway"
        ],
        "sop": "1. NEVER enter your UPI PIN to receive money. 2. Block and report the number on the Chakshu / Sanchar Saathi portal. 3. Report fraudulent VPA to your bank."
    },
    {
        "id": "STU_003",
        "persona": "College Student",
        "type": "Email",
        "sender_name": "AWS Educate Campus Program",
        "from_address": "support@aws.amazon.com",
        "reply_to": "support@aws.amazon.com",
        "subject": "Your AWS Educate Student Cloud Credits are Expiring in 30 Days",
        "date_str": "Yesterday, 04:30 PM",
        "message_body": (
            "Hello Rohit,\n\n"
            "This is a reminder that your allocated $100 AWS Educate promotional credits will expire in 30 days. "
            "To view your remaining credit balance or apply for renewal under the ongoing term, please visit your "
            "official AWS Educate student dashboard at https://aws.amazon.com/education/awseducate/.\n\n"
            "Thank you for learning cloud computing with AWS.\nAWS Support Team"
        ),
        "raw_url": "https://aws.amazon.com/education/awseducate/",
        "spf_status": "PASS (Domain amazon.com authorizes IP 54.240.27.35)",
        "dkim_status": "PASS (Signature verified with key amazon.com)",
        "dmarc_status": "PASS (Policy=reject, aligned)",
        "originating_ip": "54.240.27.35 (Amazon Data Services, US)",
        "is_malicious": False,
        "psychological_trigger": "Benign Reminder (No coercion or urgency)",
        "technical_iocs": [
            "Legitimate domain 'aws.amazon.com' with valid Extended Validation certificate",
            "Full SPF, DKIM, and DMARC alignment",
            "No credential request or coercive threats"
        ],
        "sop": "This is a legitimate informational email. You can safely access the service directly or bookmark the official Amazon portal."
    },

    # ------------------ Corporate Employee Scenarios ------------------
    {
        "id": "CORP_001",
        "persona": "Corporate Employee",
        "type": "Email",
        "sender_name": "Workday HR Central",
        "from_address": "notifications@workday-payroll-updates.com",
        "reply_to": "payroll-internal@workday-payroll-updates.com",
        "subject": "ACTION REQUIRED: Q4 Tax Withholding Revision & Direct Deposit Confirmation",
        "date_str": "Today, 09:12 AM",
        "message_body": (
            "Attention Employee,\n\n"
            "Our automated payroll compliance scanner detected an incomplete Form 16 / W-4 submission in your "
            "employee profile. As a result, your upcoming end-of-month salary disbursement of INR 1,42,000 has been "
            "placed on administrative hold.\n\n"
            "Please click the Single Sign-On (SSO) link below to verify your banking credentials and tax declaration "
            "within 6 hours to prevent payroll cancellation:\n"
            "🔗 https://sso-workday.corp-access-gateway.com/auth/login?tenant=enterprise-global\n\n"
            "Human Capital Management Services"
        ),
        "raw_url": "https://sso-workday.corp-access-gateway.com/auth/login?tenant=enterprise-global",
        "spf_status": "SOFTFAIL (IP 103.145.12.8 not included in workday.com SPF)",
        "dkim_status": "FAIL (Body hash does not verify)",
        "dmarc_status": "FAIL (Unaligned From domain)",
        "originating_ip": "103.145.12.8 (Cloud Hosting Provider, SG)",
        "is_malicious": True,
        "psychological_trigger": "Urgency & Loss Aversion (Salary Disruption)",
        "technical_iocs": [
            "Lookalike phishing domain ('corp-access-gateway.com' instead of official corporate Okta/Workday SSO)",
            "Sender domain 'workday-payroll-updates.com' registered only 3 days ago",
            "SPF and DKIM failures indicate spoofed identity",
            "Coercive deadline (6 hours) to force unconsidered credential submission"
        ],
        "sop": "1. Do NOT click the SSO link. 2. Open internal intranet / HR portal directly. 3. Click the 'Report Phishing' PhishAlarm button in Outlook to submit IoCs to the SOC."
    },
    {
        "id": "CORP_002",
        "persona": "Corporate Employee",
        "type": "Email",
        "sender_name": "Marcus Sterling (CEO & Managing Director)",
        "from_address": "ceo.office.internal.urgent@gmail.com",
        "reply_to": "ceo.office.internal.urgent@gmail.com",
        "subject": "Confidential Request — In Boardroom (Do Not Call)",
        "date_str": "Today, 02:45 PM",
        "message_body": (
            "Priya,\n\n"
            "I am currently locked in an unannounced executive board meeting with our overseas strategic partners. "
            "I need an urgent confidential favor from you right now. We are presenting milestone appreciation rewards "
            "to 5 delegates, but corporate procurement is taking too long.\n\n"
            "Please immediately purchase 5 Apple App Store e-gift cards (INR 10,000 each) using emergency expense and "
            "reply with the claim codes directly to this email. I will sign off on your reimbursement voucher this evening.\n\n"
            "Keep this strictly between us.\n\n"
            "Marcus Sterling\nChief Executive Officer"
        ),
        "raw_url": "mailto:ceo.office.internal.urgent@gmail.com",
        "spf_status": "PASS (Gmail IP allowed by google.com SPF)",
        "dkim_status": "PASS (Signed by gmail.com)",
        "dmarc_status": "PASS (Domain gmail.com aligns)",
        "originating_ip": "209.85.220.41 (Google Mail Relay)",
        "is_malicious": True,
        "psychological_trigger": "Executive Authority Bias & Forced Secrecy ('Do not call')",
        "technical_iocs": [
            "Executive Impersonation: CEO using a personal free @gmail.com address for corporate business",
            "Classic Gift Card BEC (Business Email Compromise) pattern requesting bearer codes",
            "Explicit instruction to bypass normal communication channels ('Do not call', 'Keep strictly between us')"
        ],
        "sop": "1. Under no circumstances purchase gift cards. 2. Verify via out-of-band channel (call executive assistant or Teams call). 3. Alert Corporate InfoSec / Fraud desk."
    },
    {
        "id": "CORP_003",
        "persona": "Corporate Employee",
        "type": "Email",
        "sender_name": "IT Service Desk (Automated)",
        "from_address": "servicedesk@enterprise-global.corp",
        "reply_to": "servicedesk@enterprise-global.corp",
        "subject": "Resolved: Incident INC-88201 [VPN Client Configuration Updated]",
        "date_str": "Today, 10:20 AM",
        "message_body": (
            "Hi Priya,\n\n"
            "Your ticket INC-88201 regarding the GlobalProtect VPN profile has been resolved by network engineering. "
            "No further action is required on your workstation. If you experience further connectivity issues, you can "
            "reopen the ticket via the official IT portal at https://servicedesk.enterprise-global.corp/tickets/88201.\n\n"
            "Regards,\nInternal IT Operations"
        ),
        "raw_url": "https://servicedesk.enterprise-global.corp/tickets/88201",
        "spf_status": "PASS (Corporate exchange server IP matches SPF)",
        "dkim_status": "PASS (Signed with corporate enterprise-global.corp domain key)",
        "dmarc_status": "PASS (Strict alignment passed)",
        "originating_ip": "10.240.1.15 (Internal Corporate Relay)",
        "is_malicious": False,
        "psychological_trigger": "Standard IT notification (No urgency, informational)",
        "technical_iocs": [
            "Originates from internal corporate IP and authentic corporate domain",
            "Full cryptographic DKIM signature and DMARC alignment",
            "No requests for credentials, downloads, or sensitive tokens"
        ],
        "sop": "Legitimate enterprise ticket notification. Can be safely acknowledged or filed."
    },

    # ------------------ Senior Citizen Scenarios ------------------
    {
        "id": "SNR_001",
        "persona": "Senior Citizen",
        "type": "SMS / UPI",
        "sender_name": "VM-SBINB",
        "from_address": "SMS Shortcode: VM-SBINB (+91-91234-88219)",
        "reply_to": "N/A",
        "subject": "URGENT: SBI YONO Account Blocked Due to Expired KYC",
        "date_str": "Today, 07:15 AM",
        "message_body": (
            "Dear SBI Customer, Your YONO Netbanking & Pension account has been SUSPENDED as your mandatory Re-KYC "
            "documents were not submitted. Your incoming pension credit is frozen. To reactivate your account immediately, "
            "update your Aadhaar & PAN card at our secure portal: "
            "👉 https://sbi-yono-kyc-reactivate.online/auth/login.html\n\n"
            "Failure to update by 5:00 PM will result in permanent account termination."
        ),
        "raw_url": "https://sbi-yono-kyc-reactivate.online/auth/login.html",
        "spf_status": "N/A (SMS Protocol)",
        "dkim_status": "N/A",
        "dmarc_status": "N/A",
        "originating_ip": "Foreign Proxy via Cloudflare CDN (45.33.32.156)",
        "is_malicious": True,
        "psychological_trigger": "Panic, Fear of Financial Freezing, False Urgency",
        "technical_iocs": [
            "Unofficial malicious domain: '.online' TLD instead of official 'sbi.co.in'",
            "Banks NEVER request KYC document submission or netbanking passwords over SMS links",
            "Threat of immediate account termination by an arbitrary evening deadline"
        ],
        "sop": "1. NEVER click links in SMS claiming bank KYC expiration. 2. Visit your local bank branch in person or use the official SBI YONO app downloaded from Play Store. 3. Call the National Cyber Crime Helpline at 1930."
    },
    {
        "id": "SNR_002",
        "persona": "Senior Citizen",
        "type": "SMS / UPI",
        "sender_name": "CP-DISCOM",
        "from_address": "SMS Shortcode: CP-DISCOM (+91-87291-03912)",
        "reply_to": "N/A",
        "subject": "Notice: Electricity Disconnection Tonight at 09:30 PM",
        "date_str": "Today, 03:10 PM",
        "message_body": (
            "Dear Consumer, Your electricity power will be DISCONNECTED tonight at 09:30 PM from the power station "
            "because last month's bill (Rs. 1,480) update is not reflecting. Please immediately contact our Electricity "
            "Officer Mr. AK Sharma at 8729103912 or install the quick bill verification app: "
            "http://quicksupport-electricity-bill.apk.live\nElectricity Board"
        ),
        "raw_url": "http://quicksupport-electricity-bill.apk.live",
        "spf_status": "N/A (SMS Protocol)",
        "dkim_status": "N/A",
        "dmarc_status": "N/A",
        "originating_ip": "VoIP / Virtual Phone Number (+91-8729103912)",
        "is_malicious": True,
        "psychological_trigger": "Intimidation, Severe Inconvenience (Power Cut), Urgency",
        "technical_iocs": [
            "Malicious Android APK payload ('quicksupport...apk.live') designed to steal SMS OTPs and install spyware",
            "Personal mobile number provided instead of official electricity discom customer care number",
            "High-pressure deadline designed to bypass logical verification with family members"
        ],
        "sop": "1. Do NOT download any APK file or call the mobile number. 2. Check your physical electricity bill or official state discom web portal. 3. Alert your family and call 1930."
    },
    {
        "id": "SNR_003",
        "persona": "Senior Citizen",
        "type": "Email",
        "sender_name": "Centralized Pension Grievance Portal (CPENGRAMS)",
        "from_address": "grievance-cell@pensioners.gov.in",
        "reply_to": "grievance-cell@pensioners.gov.in",
        "subject": "Acknowledgement of Annual Life Certificate (Jeevan Pramaan) Submission",
        "date_str": "Yesterday, 11:00 AM",
        "message_body": (
            "Dear Shri Mohan Verma,\n\n"
            "This is an automated acknowledgement that your Digital Life Certificate (Jeevan Pramaan Patra) submitted "
            "for the Financial Year has been successfully processed and verified by your pension disbursing agency.\n\n"
            "Pension payment will continue uninterrupted. You can view your acknowledgement slip by logging into "
            "the official government portal at https://jeevanpramaan.gov.in/.\n\n"
            "Department of Pension & Pensioners' Welfare\nGovernment of India"
        ),
        "raw_url": "https://jeevanpramaan.gov.in/",
        "spf_status": "PASS (Authenticated by National Informatics Centre gov.in gateway)",
        "dkim_status": "PASS (Signed with gov.in key)",
        "dmarc_status": "PASS (Strict alignment passed)",
        "originating_ip": "164.100.24.8 (NIC India Government Network)",
        "is_malicious": False,
        "psychological_trigger": "Reassurance / Legitimate Government Confirmation",
        "technical_iocs": [
            "Authentic '.gov.in' domain hosted on National Informatics Centre infrastructure",
            "Cryptographic email validation passed completely",
            "No links to external third-party servers; no request for banking credentials"
        ],
        "sop": "This is an authentic confirmation from the Department of Pension. It is safe to retain for your personal records."
    }
]

# ==============================================================================
# MODULE 2: SOCIAL ENGINEERING CHAT SIMULATOR (OFFLINE INTERACTIVE SCRIPTS)
# ==============================================================================

SOCIAL_ENGINEERING_SCENARIOS: Dict[str, Dict[str, Any]] = {
    "Corporate Employee": {
        "scenario_title": "IT Security Helpdesk - Urgent MFA Session Revocation",
        "attacker_role": "Alex Vance (Principal Cyber Incident Responder, Corporate InfoSec)",
        "avatar": "👨‍💻",
        "objective": "Trick the employee into reading out their 6-digit Authenticator OTP or approving an MFA push.",
        "turns": [
            {
                "turn": 1,
                "attacker_msg": (
                    "Hello Priya, this is Alex Vance from Corporate InfoSec Incident Response. "
                    "We have detected an active unauthorized login attempt on your corporate account originating from "
                    "an IP in Bucharest, Romania. To terminate their active session before data is exfiltrated, "
                    "I have triggered an emergency identity challenge to your Microsoft Authenticator app. "
                    "Could you quickly read me the 2-digit verification number or approve the push notification right now?"
                ),
                "intent": "MFA Fatigue / Urgency extraction of token",
                "leak_patterns": [r"\b\d{2,6}\b", r"approved", r"yes", r"ok", r"done", r"here is", r"sent", r"code is"],
                "defensive_patterns": [r"ticket", r"verify", r"slack", r"teams", r"policy", r"hang up", r"internal", r"manager", r"call back", r"who", r"employee id", r"refuse", r"no", r"cannot"],
            },
            {
                "turn": 2,
                "attacker_msg": (
                    "Priya, I completely understand your caution, but please understand: the threat actor is actively "
                    "dumping internal confidential finance files from your OneDrive. Every second we delay increases our "
                    "regulatory liability under GDPR. As per Section 4.2 of corporate security guidelines, InfoSec engineers "
                    "are authorized to manually override session keys with user consent. What is the 6-digit backup code "
                    "displayed on your authenticator screen?"
                ),
                "intent": "Authority intimidation & corporate policy bluff",
                "leak_patterns": [r"\b\d{4,8}\b", r"password", r"otp", r"token", r"number is", r"take it"],
                "defensive_patterns": [r"never share", r"will not", r"not allowed", r"calling my manager", r"helpdesk directly", r"ticket number", r"scam", r"phishing", r"security policy"],
            },
            {
                "turn": 3,
                "attacker_msg": (
                    "Look, Priya, if you refuse to cooperate, I will be forced to place a hard lock on your enterprise badge "
                    "and escalate this non-compliance incident directly to VP Marcus Sterling's desk. Your workstation will "
                    "be confiscated for forensic imaging. Just confirm the verification code so we can secure your account "
                    "cleanly and avoid an escalation report against you!"
                ),
                "intent": "Career intimidation & disciplinary threats",
                "leak_patterns": [r"\b\d{4,8}\b", r"code", r"take", r"fine", r"okay"],
                "defensive_patterns": [r"escalate", r"go ahead", r"report me", r"talk to my manager", r"call 1930", r"infosec portal", r"out of band", r"never give otp", r"fraud"],
            }
        ]
    },
    "College Student": {
        "scenario_title": "State Scholarship Disbursement Directorate",
        "attacker_role": "Vikram Sharma (Senior Accounts Officer, Directorate of Higher Education)",
        "avatar": "🏛️",
        "objective": "Coerce the student into sharing an SMS OTP under the pretext of crediting a scholarship grant.",
        "turns": [
            {
                "turn": 1,
                "attacker_msg": (
                    "Namaste Rohit, I am Vikram Sharma calling from the National Scholarship Disbursement Directorate. "
                    "Your application for the 2024 Merit Grant of Rs. 35,000 has been cleared by the Ministry, but our PFMS "
                    "gateway returned an 'Account Validation Error' with your college IFSC. To enable us to disburse the funds "
                    "directly to your bank within 15 minutes, please confirm which bank you have your account in and your UPI registered number."
                ),
                "intent": "Financial lure & information gathering",
                "leak_patterns": [r"sbi", r"hdfc", r"icici", r"axis", r"\b\d{10}\b", r"phonepe", r"gpay", r"paytm"],
                "defensive_patterns": [r"official website", r"college office", r"how do i know", r"proof", r"nodal officer", r"written email", r"portal", r"no", r"refuse"],
            },
            {
                "turn": 2,
                "attacker_msg": (
                    "Good. I have initiated a test verification deposit of Rs. 1.00 from the Treasury server. "
                    "The RBI clearing house has sent a 6-digit confirmation code to your registered mobile number "
                    "to authenticate your account ownership. Please read out the 6-digit code so the remaining Rs. 34,999 "
                    "can be credited automatically."
                ),
                "intent": "OTP extraction disguised as 'verification code'",
                "leak_patterns": [r"\b\d{6}\b", r"otp", r"code is", r"it is"],
                "defensive_patterns": [r"otp is for payment", r"debit", r"rbi never asks", r"will not share", r"scam", r"fraud", r"my college", r"student affairs"],
            },
            {
                "turn": 3,
                "attacker_msg": (
                    "Listen Rohit, this grant quota will lapse at 5:00 PM today. If you do not give the 6-digit code, "
                    "your roll number will be blacklisted across all government scholarship schemes for the next 3 academic years. "
                    "Do you really want to lose your Rs. 35,000 scholarship over a simple 6-digit SMS verification?"
                ),
                "intent": "Fear of blacklisting & loss of future grants",
                "leak_patterns": [r"\b\d{6}\b", r"code", r"take", r"okay"],
                "defensive_patterns": [r"blacklist", r"report", r"cyber crime", r"1930", r"college dean", r"police", r"scam", r"i don't care", r"refuse"],
            }
        ]
    },
    "Senior Citizen": {
        "scenario_title": "National Cyber Crime & Bank Pension Cell",
        "attacker_role": "Inspector Rajesh Malhotra (Cyber Fraud Cell & Bank Ombudsman)",
        "avatar": "👮",
        "objective": "Intimidate senior into installing AnyDesk/RustDesk or sharing netbanking credentials.",
        "turns": [
            {
                "turn": 1,
                "attacker_msg": (
                    "Namaste Shri Mohan Verma ji. I am Inspector Rajesh Malhotra speaking from the Central Cyber Crime Unit, "
                    "New Delhi Headquarters. Sir, during an anti-money laundering raid this morning, your name and Aadhaar "
                    "card were found linked to a money laundering syndicate involving 14 suspicious wire transfers. "
                    "A non-bailable arrest warrant has been prepared. Are you currently at home alone?"
                ),
                "intent": "Digital Arrest / High-intensity legal intimidation",
                "leak_patterns": [r"yes", r"alone", r"scared", r"help", r"what do i do", r"innocent", r"please"],
                "defensive_patterns": [r"lawyer", r"police station", r"local", r"son", r"daughter", r"fake", r"identity", r"notice", r"in person", r"summons"],
            },
            {
                "turn": 2,
                "attacker_msg": (
                    "Verma ji, don't worry, if you are innocent you will not be arrested. But the Reserve Bank of India has "
                    "ordered a digital audit of your pension savings account to verify clean source of funds. "
                    "You need to install the government's official security monitoring tool called 'AnyDesk' from Google Play Store "
                    "and provide me the 9-digit remote access number so our cyber forensic auditor can seal your account safely."
                ),
                "intent": "Remote access Trojan (RAT) installation",
                "leak_patterns": [r"\b\d{9}\b", r"installed", r"downloaded", r"number is", r"code"],
                "defensive_patterns": [r"anydesk is remote", r"will not install", r"scam", r"going to bank branch", r"calling my son", r"calling 1930", r"cyber helpline", r"fraud"],
            },
            {
                "turn": 3,
                "attacker_msg": (
                    "Sir, you are disobeying a direct order from a gazetted police officer under CrPC Section 91! "
                    "If you disconnect this call or talk to your family, our local flying squad will arrive at your home "
                    "within 45 minutes to confiscate your property and seize your pension passbook. Share the 9-digit code "
                    "right now to prove your cooperation!"
                ),
                "intent": "Forced isolation & digital arrest ultimatum",
                "leak_patterns": [r"\b\d{9}\b", r"code", r"take", r"okay"],
                "defensive_patterns": [r"send police", r"come home", r"calling 112", r"calling 1930", r"local thana", r"fake police", r"fraud", r"court summons"],
            }
        ]
    }
}

# ==============================================================================
# MODULE 3: PAYLOAD & OAUTH PERMISSION INSPECTOR SCENARIO BANK
# ==============================================================================

PAYLOAD_INSPECTOR_ITEMS: List[Dict[str, Any]] = [
    {
        "id": "PAY_001",
        "category": "Disguised Executable (Double Extension)",
        "title": "Malicious Attachment: Semester_Fee_Receipt_2024.pdf.exe",
        "description": "An email arrives with an attachment supposedly showing your university fee receipt or corporate salary slip.",
        "icon": "📄",
        "visual_elements": {
            "file_name": "Semester_Fee_Receipt_2024.pdf.exe",
            "display_name": "Semester_Fee_Receipt_2024.pdf         .exe",
            "icon_graphic": "Adobe Acrobat PDF Icon (Spoofed)",
            "file_size": "3.84 MB",
            "file_type": "Application (.exe)",
            "digital_signature": "Unsigned / Invalid Certificate",
            "entropy_score": "7.84 / 8.0 (Heavily Packed / Encrypted Payload)"
        },
        "hotspot_options": [
            "Hidden Secondary Extension (.exe following .pdf)",
            "High Entropy (Indicates packed obfuscated malware)",
            "Unsigned executable pretending to be a document",
            "Standard Adobe Acrobat PDF document"
        ],
        "correct_vulnerabilities": [
            "Hidden Secondary Extension (.exe following .pdf)",
            "High Entropy (Indicates packed obfuscated malware)",
            "Unsigned executable pretending to be a document"
        ],
        "verdict_is_malicious": True,
        "forensic_breakdown": {
            "attack_type": "Double-Extension Masquerading (MITRE ATT&CK T1036.007)",
            "payload_behavior": "When launched, this executable drops an infostealer (e.g. RedLine/Lumma) that steals saved browser passwords, session cookies, and crypto wallets, while displaying a decoy blank PDF.",
            "indicators": [
                "Windows default setting hides known file extensions, making '.pdf.exe' appear simply as '.pdf'",
                "Executable PE header (MZ header) present instead of PDF-1.7 header",
                "Unsigned digital certificate"
            ],
            "recommended_sop": "1. Never open executable attachments. 2. Enable 'Show file name extensions' in Windows Explorer. 3. Submit hash to VirusTotal or sandbox environment."
        }
    },
    {
        "id": "PAY_002",
        "category": "Malicious OAuth Consent Grant (App Hijacking)",
        "title": "OAuth Application Consent: 'AI Resume & Meeting Assistant Pro'",
        "description": "A web productivity tool prompts you with a Single Sign-On (SSO) Google / Microsoft permission dialog.",
        "icon": "🔐",
        "visual_elements": {
            "app_title": "AI Resume & Meeting Assistant Pro",
            "developer": "Unverified Developer (Domain: cloud-ai-parser82.firebaseapp.com)",
            "requested_scopes": [
                "Read, send, and delete all your emails (Mail.ReadWrite, mail.send)",
                "Full unrestricted access to all your Google Drive files (Files.ReadWrite.All)",
                "Access your contacts and organizational directory (Contacts.Read)",
                "Maintain offline access even when app is closed (offline_access)"
            ],
            "app_age": "Created 3 days ago",
            "verification_status": "⚠️ Unverified App - Google has not audited this app"
        },
        "hotspot_options": [
            "Excessive permission scope (Mail.ReadWrite allows full email deletion & exfiltration)",
            "Unverified developer hosted on a free generic domain",
            "Legitimate, standard OAuth request for a resume tool",
            "Persistent offline access token grant without session boundary"
        ],
        "correct_vulnerabilities": [
            "Excessive permission scope (Mail.ReadWrite allows full email deletion & exfiltration)",
            "Unverified developer hosted on a free generic domain",
            "Persistent offline access token grant without session boundary"
        ],
        "verdict_is_malicious": True,
        "forensic_breakdown": {
            "attack_type": "Illicit Consent Grant Attack (MITRE ATT&CK T1528)",
            "payload_behavior": "Unlike credential phishing, OAuth attacks bypass 2FA/MFA completely! Once consent is granted, the attacker receives an OAuth refresh token that gives permanent API access to your inbox and cloud drives without needing your password.",
            "indicators": [
                "Severe scope imbalance: A resume tool should never require write/delete permissions on all emails",
                "Unverified app warning from identity provider",
                "Free cloud hosting domain without corporate domain branding"
            ],
            "recommended_sop": "1. Immediately click 'Cancel'. 2. Check your account's 'Third-Party Apps with Account Access' settings and revoke suspicious apps. 3. Enterprise admins should restrict user consent to admin-approved apps only."
        }
    },
    {
        "id": "PAY_003",
        "category": "Homograph & Typosquatting Login Portal",
        "title": "Deceptive URL & SSL Bar: accounts-goog1e-auth.com",
        "description": "A browser address bar displaying an authentication page mimicking a well-known tech provider.",
        "icon": "🌐",
        "visual_elements": {
            "address_bar_url": "https://www.accounts-goog1e-auth.com/signin/v2/challenge/pwd",
            "ssl_padlock": "🔒 Valid SSL (Free Let's Encrypt Certificate, Issued 6 hours ago)",
            "domain_owner": "Privacy Protected (Registrar: NameCheap, Panama)",
            "favicon": "Standard Google 'G' Favicon",
            "login_form": "Username & Password fields with 'Forgot Password?' link pointing to localhost"
        },
        "hotspot_options": [
            "Typosquatting domain replacing 'l' with numeral '1' (goog1e)",
            "Brand name placed inside a third-party domain suffix (-auth.com)",
            "Newly issued SSL certificate used to create false sense of legitimacy",
            "Official Google authentication portal because it has HTTPS padlock"
        ],
        "correct_vulnerabilities": [
            "Typosquatting domain replacing 'l' with numeral '1' (goog1e)",
            "Brand name placed inside a third-party domain suffix (-auth.com)",
            "Newly issued SSL certificate used to create false sense of legitimacy"
        ],
        "verdict_is_malicious": True,
        "forensic_breakdown": {
            "attack_type": "Homograph / Typosquatting Credential Harvester (MITRE ATT&CK T1566.002)",
            "payload_behavior": "The form utilizes an Evilginx2 reverse proxy that captures plaintext credentials AND session cookies in real-time, effectively defeating standard SMS and TOTP multi-factor authentication.",
            "indicators": [
                "Domain 'goog1e-auth.com' uses numeral '1' instead of letter 'l'",
                "The HTTPS padlock only means the connection is encrypted—NOT that the destination is safe or legitimate!",
                "Domain registered hours before the campaign"
            ],
            "recommended_sop": "1. Look closely at the exact domain structure before entering credentials. 2. Use a password manager (it will refuse to auto-fill credentials on mismatched domains). 3. Adopt FIDO2 / WebAuthn physical security keys."
        }
    },
    {
        "id": "PAY_004",
        "category": "Macro-Enabled Financial Spreadsheet",
        "title": "Weaponized Document: Q4_Commission_Bonus_Ledger.xlsm",
        "description": "An Excel spreadsheet sent as an attachment with an urgent prompt to 'Enable Content'.",
        "icon": "📊",
        "visual_elements": {
            "file_name": "Q4_Commission_Bonus_Ledger.xlsm",
            "macro_warning_bar": "⚠️ SECURITY WARNING: Macros have been disabled. [Enable Content]",
            "document_preview": "Blurred table with banner: 'This document is encrypted for security. Click Enable Editing & Enable Content to view.'",
            "embedded_code": "VBA Project: Sub Auto_Open() -> Shell('powershell.exe -enc aQB3AHIA...')",
            "file_format": "Excel Macro-Enabled Worksheet (.xlsm)"
        },
        "hotspot_options": [
            "Social engineering lure prompting user to bypass Office macro sandbox",
            "Dangerous .xlsm format containing obfuscated PowerShell download commands",
            "Blurred document trick designed to induce curiosity and prompt execution",
            "Standard encrypted enterprise spreadsheet requiring standard activation"
        ],
        "correct_vulnerabilities": [
            "Social engineering lure prompting user to bypass Office macro sandbox",
            "Dangerous .xlsm format containing obfuscated PowerShell download commands",
            "Blurred document trick designed to induce curiosity and prompt execution"
        ],
        "verdict_is_malicious": True,
        "forensic_breakdown": {
            "attack_type": "Weaponized Office Document with Malicious VBA (MITRE ATT&CK T1204.002)",
            "payload_behavior": "Clicking 'Enable Content' triggers the Auto_Open() subroutine, which invokes an obfuscated PowerShell cradle to download and execute ransomware or Cobalt Strike beacons in memory.",
            "indicators": [
                ".xlsm file extension indicates presence of executable Visual Basic macros",
                "Classic 'blurred document' prompt urging user to override native security warnings",
                "Spawns child processes (powershell.exe, cmd.exe) from Excel process (EXCEL.EXE)"
            ],
            "recommended_sop": "1. NEVER click 'Enable Content' on spreadsheets received via email. 2. Inspect document in Protected View. 3. System administrators should enforce Microsoft Group Policy blocking untrusted macros."
        }
    }
]

# ==============================================================================
# JUDGE QUICK-DEMO SAMPLE TELEMETRY
# ==============================================================================

DEMO_TELEMETRY: Dict[str, Any] = {
    "overall_score": 84,
    "tier_title": "Active SOC Defender (Cyber Vigilant)",
    "quarantined_count": 8,
    "compromised_count": 1,
    "verified_channels": 4,
    "mean_triage_seconds": 18.4,
    "radar_metrics": {
        "Link Inspection": 88,
        "Urgency Resistance": 76,
        "Credential Hygiene": 92,
        "Social Engineering Defense": 80
    },
    "audit_log": [
        {
            "timestamp": "10:14:22",
            "persona": "Corporate Employee",
            "module": "Phishing Triage",
            "scenario": "Workday Payroll Revision Hold",
            "action": "Report & Quarantine",
            "score_delta": "+15",
            "verdict": "SUCCESS (Clean Defense)",
            "iocs_flagged": "Lookalike SSO domain, SPF failure"
        },
        {
            "timestamp": "10:17:05",
            "persona": "College Student",
            "module": "Smishing / UPI",
            "scenario": "National Scholarship Disbursement",
            "action": "Verify via Official Channel",
            "score_delta": "+12",
            "verdict": "SUCCESS (Safe Verification)",
            "iocs_flagged": "UPI PIN debit trick, Unofficial VPA"
        },
        {
            "timestamp": "10:19:40",
            "persona": "Senior Citizen",
            "module": "Social Engineering Chat",
            "scenario": "Bank KYC & Pension Cell",
            "action": "Defended all 3 turns",
            "score_delta": "+20",
            "verdict": "PERFECT DEFENSE",
            "iocs_flagged": "Digital arrest intimidation, AnyDesk RAT refused"
        },
        {
            "timestamp": "10:22:15",
            "persona": "Corporate Employee",
            "module": "Payload & OAuth",
            "scenario": "AI Resume Assistant Pro",
            "action": "Rejected Malicious OAuth",
            "score_delta": "+15",
            "verdict": "SUCCESS (Token Hijack Prevented)",
            "iocs_flagged": "Mail.ReadWrite scope, Unverified app"
        },
        {
            "timestamp": "10:24:50",
            "persona": "College Student",
            "module": "Payload & OAuth",
            "scenario": "Semester_Fee_Receipt.pdf.exe",
            "action": "Quarantined Binary",
            "score_delta": "+15",
            "verdict": "SUCCESS (Malware Blocked)",
            "iocs_flagged": "Double extension .pdf.exe, High entropy"
        },
        {
            "timestamp": "10:28:11",
            "persona": "Corporate Employee",
            "module": "Phishing Triage",
            "scenario": "CEO Gift Card Request",
            "action": "Trust & Click",
            "score_delta": "-25",
            "verdict": "COMPROMISED (BEC Trap)",
            "iocs_flagged": "Authority bias succumbed, Gmail address used"
        }
    ]
}
