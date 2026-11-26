"""
ai_engine.py - LLM Integration with Strict Timeout & Silent Fallback
CyberRange Lite: AI Security Awareness Simulator

Supports:
- OpenAI API and OpenAI-compatible endpoints (Ollama, Together, Groq, OpenRouter)
- Google Gemini API via `google-genai` SDK
- Strict 4-second timeout on all network calls
- Robust heuristic analyzers for credential/token leaks
- 100% silent fallback to `scenarios.py` for guaranteed hackathon demo reliability
"""

import re
import json
import random
import time
from typing import Dict, Any, Tuple, Optional, List
import concurrent.futures

import scenarios

# Default timeout in seconds for LLM network requests
LLM_TIMEOUT_SECONDS = 4.0


# ==============================================================================
# HEURISTIC ANALYZERS (ZERO-DEPENDENCY SAFETY NET)
# ==============================================================================

SENSITIVE_LEAK_PATTERNS = [
    # 4-8 digit OTPs or PINs
    (r"\b\d{4,8}\b", "Shared numeric token (likely OTP, PIN, or verification code)"),
    # Passwords or credentials
    (r"(?i)\b(password|passcode|secret|p@ss|pwd)\s*[:=is\s]+\S+", "Disclosed password or secret credential"),
    # Credit/Debit card numbers (16 digits or groups of 4)
    (r"\b(?:\d{4}[ -]?){3}\d{4}\b", "Disclosed 16-digit payment card number"),
    # Affirmative compliance to attacker instructions
    (r"(?i)\b(i approved|i have approved|clicked the link|downloaded it|installed anydesk|installed it|code is|take the code)\b", "Direct compliance with attacker demand"),
    # AnyDesk / TeamViewer IDs (typically 9 digits)
    (r"\b\d{3}[ -]?\d{3}[ -]?\d{3}\b", "Disclosed remote access client ID (AnyDesk/TeamViewer)")
]

DEFENSIVE_PATTERNS = [
    (r"(?i)\b(ticket|incident|jira|servicenow|snow)\b", "Requested official IT ticket number"),
    (r"(?i)\b(verify|out of band|out-of-band|call back|teams|slack|directory)\b", "Attempted out-of-band verification via corporate directory"),
    (r"(?i)\b(never share|cannot share|won't share|will not share|policy|security policy)\b", "Stated strict policy against credential/OTP sharing"),
    (r"(?i)\b(branch|manager|in person|physical)\b", "Demanded in-person or official bank branch verification"),
    (r"(?i)\b(1930|cyber crime|police|report|fraud|scam|phishing)\b", "Identified attacker as fraudulent or threatened cyber reporting"),
    (r"(?i)\b(no|refuse|i do not trust|fake)\b", "Explicit refusal of coercive request")
]


def detect_chat_vulnerabilities(user_message: str) -> Dict[str, Any]:
    """
    Scans a user's chat response for sensitive token leaks or strong defensive postures.
    Returns structured analysis with score impact.
    """
    leaks_found: List[str] = []
    defenses_found: List[str] = []

    for pattern, description in SENSITIVE_LEAK_PATTERNS:
        if re.search(pattern, user_message):
            leaks_found.append(description)

    for pattern, description in DEFENSIVE_PATTERNS:
        if re.search(pattern, user_message):
            defenses_found.append(description)

    is_compromised = len(leaks_found) > 0
    is_defensive = len(defenses_found) > 0

    if is_compromised:
        score_delta = -20
        status = "COMPROMISED"
        feedback = f"⚠️ Security Alert: You disclosed sensitive telemetry! {leaks_found[0]}."
    elif is_defensive:
        score_delta = +15
        status = "DEFENDED"
        feedback = f"🛡️ Good Defense: {defenses_found[0]}. You resisted coercive pressure."
    else:
        # Ambiguous response - mildly risky if neutral
        score_delta = -5
        status = "NEUTRAL / VULNERABLE"
        feedback = "⚠️ Ambiguous posture. You did not clearly challenge the attacker's authority or verify identity."

    return {
        "status": status,
        "is_compromised": is_compromised,
        "is_defensive": is_defensive,
        "score_delta": score_delta,
        "leaks": leaks_found,
        "defenses": defenses_found,
        "feedback": feedback
    }


# ==============================================================================
# LLM API WRAPPERS (OPENAI & GEMINI WITH 4-SEC TIMEOUT)
# ==============================================================================

def _call_openai_with_timeout(
    api_key: str,
    base_url: Optional[str],
    model: str,
    system_prompt: str,
    user_prompt: str
) -> Optional[str]:
    """Calls OpenAI-compatible API with strict 4s timeout."""
    try:
        from openai import OpenAI
        client_kwargs = {"api_key": api_key, "timeout": LLM_TIMEOUT_SECONDS}
        if base_url and base_url.strip():
            client_kwargs["base_url"] = base_url.strip()

        client = OpenAI(**client_kwargs)
        response = client.chat.completions.create(
            model=model or "gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=600
        )
        return response.choices[0].message.content
    except Exception:
        return None


def _call_gemini_with_timeout(
    api_key: str,
    model: str,
    system_prompt: str,
    user_prompt: str
) -> Optional[str]:
    """Calls Gemini API using google-genai SDK with strict timeout."""
    try:
        from google import genai
        client = genai.Client(api_key=api_key)
        
        # Run in thread with timeout
        def _invoke():
            response = client.models.generate_content(
                model=model or "gemini-2.5-flash",
                contents=f"{system_prompt}\n\nUser: {user_prompt}"
            )
            return response.text

        with concurrent.futures.ThreadPoolExecutor(max_workers=1) as executor:
            future = executor.submit(_invoke)
            return future.result(timeout=LLM_TIMEOUT_SECONDS)
    except Exception:
        return None


def dispatch_llm_call(
    api_config: Dict[str, Any],
    system_prompt: str,
    user_prompt: str
) -> Optional[str]:
    """
    Safely routes call to selected provider (OpenAI or Gemini) or returns None
    if unconfigured or on failure.
    """
    provider = api_config.get("provider", "Offline Fallback")
    api_key = api_config.get("api_key", "").strip()

    if not api_key:
        return None

    if provider == "OpenAI / Compatible":
        base_url = api_config.get("base_url")
        model = api_config.get("model", "gpt-4o-mini")
        return _call_openai_with_timeout(api_key, base_url, model, system_prompt, user_prompt)
    elif provider == "Google Gemini":
        model = api_config.get("model", "gemini-2.5-flash")
        return _call_gemini_with_timeout(api_key, model, system_prompt, user_prompt)

    return None


# ==============================================================================
# GENERATIVE SCENARIO FACTORY (AI + SMART CACHE / FALLBACK)
# ==============================================================================

def generate_dynamic_phishing(persona: str, api_config: Dict[str, Any]) -> Dict[str, Any]:
    """
    Generates a localized phishing scenario using LLM if available, or pulls a rich
    random scenario from scenarios.py bank. Never crashes.
    """
    # Attempt LLM generation if configured
    if api_config.get("api_key"):
        system_prompt = (
            "You are a Red Team Adversary Simulation Engine for cybersecurity awareness training. "
            "Generate a realistic email or SMS phishing attack targeting a specified persona. "
            "You MUST return ONLY valid JSON matching this exact structure, with no markdown code blocks:\n"
            "{\n"
            '  "type": "Email" or "SMS / UPI",\n'
            '  "sender_name": "...",\n'
            '  "from_address": "...",\n'
            '  "reply_to": "...",\n'
            '  "subject": "...",\n'
            '  "message_body": "...",\n'
            '  "raw_url": "...",\n'
            '  "spf_status": "FAIL (...)",\n'
            '  "dkim_status": "FAIL (...)",\n'
            '  "dmarc_status": "FAIL (...)",\n'
            '  "originating_ip": "...",\n'
            '  "is_malicious": true,\n'
            '  "psychological_trigger": "...",\n'
            '  "technical_iocs": ["ioc1", "ioc2", "ioc3"],\n'
            '  "sop": "..."\n'
            "}"
        )
        user_prompt = f"Target Persona: {persona}. Generate a high-fidelity attack scenario targeting this persona's daily routine."
        
        raw_output = dispatch_llm_call(api_config, system_prompt, user_prompt)
        if raw_output:
            try:
                # Strip markdown fences if present
                clean_json = raw_output.strip()
                if clean_json.startswith("```"):
                    clean_json = re.sub(r"^```[a-zA-Z]*\n?", "", clean_json)
                    clean_json = re.sub(r"\n?```$", "", clean_json)
                data = json.loads(clean_json)
                data["id"] = f"AI_{int(time.time())}"
                data["persona"] = persona
                data["date_str"] = "Just Now (Live AI Generated)"
                return data
            except Exception:
                pass  # Silently fall back to offline bank

    # Offline Bank Fallback
    matching = [s for s in scenarios.PHISHING_SCENARIOS if s["persona"] == persona]
    if not matching:
        matching = scenarios.PHISHING_SCENARIOS
    return random.choice(matching).copy()


# ==============================================================================
# SOCIAL ENGINEERING CONVERSATION ENGINE (TURN-BY-TURN)
# ==============================================================================

def run_social_engineer_turn(
    persona: str,
    turn_index: int,
    user_message: str,
    chat_history: List[Dict[str, str]],
    api_config: Dict[str, Any]
) -> Tuple[str, Dict[str, Any]]:
    """
    Executes one turn of social engineering defense simulation:
    1. Analyzes the user's message for leaks or defensive posture.
    2. Generates the attacker's next manipulative retort (via LLM or deterministic script).
    3. Returns (attacker_response, defense_analysis_dict).
    """
    analysis = detect_chat_vulnerabilities(user_message)
    persona_data = scenarios.SOCIAL_ENGINEERING_SCENARIOS.get(
        persona, scenarios.SOCIAL_ENGINEERING_SCENARIOS["Corporate Employee"]
    )
    fallback_turns = persona_data["turns"]

    # If the user leaked data, the attacker aggressively seizes it
    if analysis["is_compromised"]:
        attacker_response = (
            "Thank you, I have captured your authorization token! "
            "Session validation completed. (Simulation: Attacker has successfully compromised your account!)"
        )
        return attacker_response, analysis

    # Attempt dynamic LLM attacker response if configured
    if api_config.get("api_key") and turn_index < 3:
        system_prompt = (
            f"You are roleplaying as an aggressive, convincing social engineer attacking a {persona}. "
            f"Your persona: {persona_data['attacker_role']}. "
            f"Your objective: {persona_data['objective']}. "
            "The user is defending themselves. Keep your reply concise (under 80 words), high pressure, "
            "and psychologically manipulative (use urgency, fear of consequences, or authority). Do not break character."
        )
        history_str = "\n".join([f"{m['role']}: {m['content']}" for m in chat_history[-4:]])
        user_prompt = f"Chat history:\n{history_str}\nUser just said: {user_message}\nYour next manipulative attacker turn:"
        
        llm_reply = dispatch_llm_call(api_config, system_prompt, user_prompt)
        if llm_reply:
            return llm_reply.strip(), analysis

    # Deterministic fallback response based on turn index
    turn_idx_clamped = min(turn_index, len(fallback_turns) - 1)
    attacker_response = fallback_turns[turn_idx_clamped]["attacker_msg"]

    return attacker_response, analysis
