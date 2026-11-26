"""
game_logic.py - Gamification Engine & Round Logic for InboxZero
Manages scoring, streak multipliers, speed bonuses, 10-card progressive sampling,
timeout mechanics, and judge demo telemetry.
"""

import time
import random
from typing import List, Dict, Any, Tuple

from dataset import SCENARIOS

# Time limits in seconds per progressive difficulty round
DIFFICULTY_TIME_LIMITS: Dict[str, int] = {
    "Easy": 25,
    "Medium": 20,
    "Hard": 15
}


def sample_round_deck(
    category: str,
    difficulty: str = "Easy",
    persona: str = "All",
    num_cards: int = 10
) -> List[Dict[str, Any]]:
    """
    Randomly selects 10 unique scenarios for the chosen category and difficulty tier.
    Guarantees exactly 10 unique cards with a balanced mix of genuine safe items and real threats.
    """
    # 1. Primary pool: matching category and difficulty
    tier_pool = [s for s in SCENARIOS if s.get("category") == category and s.get("difficulty") == difficulty]

    # Category pool for fallback if tier pool is smaller than num_cards
    cat_pool = [s for s in SCENARIOS if s.get("category") == category]
    if not cat_pool:
        cat_pool = SCENARIOS

    # Filter by persona if applicable and sufficient items exist
    if persona and persona != "All":
        p_tier = [s for s in tier_pool if persona in s.get("personas", [])]
        if len(p_tier) >= num_cards:
            tier_pool = p_tier

    # Separate threats and safe items in primary tier pool
    threats = [s for s in tier_pool if s.get("is_threat", False)]
    safe_items = [s for s in tier_pool if not s.get("is_threat", False)]

    half = num_cards // 2
    picked_threats = random.sample(threats, min(half, len(threats))) if threats else []
    picked_safe = random.sample(safe_items, min(num_cards - len(picked_threats), len(safe_items))) if safe_items else []

    selected = picked_threats + picked_safe

    # Fill from remaining tier pool
    remaining_tier = [s for s in tier_pool if s not in selected]
    while len(selected) < num_cards and remaining_tier:
        selected.append(remaining_tier.pop(random.randrange(len(remaining_tier))))

    # If tier pool has fewer than 10, fill from category pool (avoiding duplicates)
    remaining_cat = [s for s in cat_pool if s not in selected]
    while len(selected) < num_cards and remaining_cat:
        selected.append(remaining_cat.pop(random.randrange(len(remaining_cat))))

    # Fallback to general pool if needed
    remaining_all = [s for s in SCENARIOS if s not in selected]
    while len(selected) < num_cards and remaining_all:
        selected.append(remaining_all.pop(random.randrange(len(remaining_all))))

    # Shuffle so safe vs threat order is completely unpredictable
    random.shuffle(selected)
    return selected[:num_cards]


def evaluate_decision(
    scenario: Dict[str, Any],
    user_decision: str,
    elapsed_seconds: float,
    current_streak: int,
    difficulty: str = "Easy",
    is_timeout: bool = False
) -> Dict[str, Any]:
    """
    Evaluates the user's action against the scenario's true nature.
    Computes speed bonus, streak multiplier, and points.
    Handles timeout condition (0 pts, streak reset).
    """
    is_threat = scenario["is_threat"]
    recommended = scenario["recommended_action"]

    # Handle timeout
    if is_timeout:
        return {
            "is_correct": False,
            "is_partial": False,
            "is_timeout": True,
            "feedback_status": "TIMEOUT",
            "user_decision": "Timed Out",
            "is_threat": is_threat,
            "base_points": 0,
            "speed_bonus": 0,
            "streak_bonus": 0,
            "total_points": 0,
            "elapsed_seconds": round(elapsed_seconds, 1),
            "new_streak": 0,
            "scenario": scenario
        }

    # Evaluate action correctness
    is_correct = False
    is_partial = False
    feedback_status = "WRONG"

    if not is_threat:
        # Legitimate scenario
        if user_decision == "Safe / Trust It":
            is_correct = True
            feedback_status = "CORRECT"
        elif user_decision == "Verify First":
            is_partial = True
            feedback_status = "CAUTIOUS"
        else:  # "Report Threat"
            is_correct = False
            feedback_status = "FALSE_ALARM"
    else:
        # Threat scenario
        if user_decision in ("Report Threat", "Verify First"):
            is_correct = True
            feedback_status = "CORRECT"
        else:  # "Safe / Trust It"
            is_correct = False
            feedback_status = "COMPROMISED"

    # Calculate points and speed bonus
    base_points = 0
    speed_bonus = 0
    streak_bonus = 0
    new_streak = current_streak

    if is_correct:
        base_points = 100
        new_streak = current_streak + 1

        # Difficulty-dependent speed thresholds
        if difficulty == "Easy":
            if elapsed_seconds < 8.0:
                speed_bonus = 50
            elif elapsed_seconds < 15.0:
                speed_bonus = 25
            elif elapsed_seconds < 20.0:
                speed_bonus = 10
        elif difficulty == "Medium":
            if elapsed_seconds < 6.0:
                speed_bonus = 50
            elif elapsed_seconds < 12.0:
                speed_bonus = 25
            elif elapsed_seconds < 16.0:
                speed_bonus = 10
        else:  # Hard
            if elapsed_seconds < 5.0:
                speed_bonus = 50
            elif elapsed_seconds < 9.0:
                speed_bonus = 25
            elif elapsed_seconds < 12.0:
                speed_bonus = 10

        # Streak multiplier bonus (after 1st consecutive correct)
        if new_streak > 1:
            streak_bonus = (new_streak - 1) * 20

    elif is_partial:
        base_points = 60
        new_streak = current_streak
        if elapsed_seconds < 12.0:
            speed_bonus = 15
    else:
        base_points = 0
        speed_bonus = 0
        streak_bonus = 0
        new_streak = 0

    total_points = base_points + speed_bonus + streak_bonus

    return {
        "is_correct": is_correct or is_partial,
        "is_partial": is_partial,
        "is_timeout": False,
        "feedback_status": feedback_status,
        "user_decision": user_decision,
        "is_threat": is_threat,
        "base_points": base_points,
        "speed_bonus": speed_bonus,
        "streak_bonus": streak_bonus,
        "total_points": total_points,
        "elapsed_seconds": round(elapsed_seconds, 1),
        "new_streak": new_streak,
        "scenario": scenario
    }


def get_judge_demo_data() -> Dict[str, Any]:
    """
    Returns benchmark evaluation data for hackathon judges
    to immediately preview the 4-axis radar chart, reaction times, and audit report.
    """
    return {
        "overall_score": 1340,
        "accuracy_pct": 90,
        "average_time_sec": 6.8,
        "best_streak": 7,
        "lives_remaining": 3,
        "category_metrics": {
            "Spot the Fake Link": 94,
            "Spot Safe vs. Urgent": 86,
            "Chat Scam Defense": 90,
            "Safe Downloads & Logins": 92
        },
        "recent_history": [
            {
                "title": "Amazon.in Order Delivery Confirmation",
                "difficulty": "Easy",
                "nature": "Safe",
                "user_choice": "Safe / Trust It",
                "result": "Correct",
                "points": "+150 pts",
                "time": "4.2s"
            },
            {
                "title": "PayPal Account Locked - Misspelled Domain",
                "difficulty": "Easy",
                "nature": "Threat (Phishing)",
                "user_choice": "Report Threat",
                "result": "Correct",
                "points": "+170 pts (🔥 2x)",
                "time": "5.1s"
            },
            {
                "title": "IT Helpdesk Emergency MFA Push",
                "difficulty": "Medium",
                "nature": "Threat (MFA Fatigue)",
                "user_choice": "Report Threat",
                "result": "Correct",
                "points": "+190 pts (🔥 3x)",
                "time": "7.4s"
            },
            {
                "title": "Google Security Checkup - Subdomain Trap",
                "difficulty": "Hard",
                "nature": "Threat (Subdomain Phishing)",
                "user_choice": "Report Threat",
                "result": "Correct",
                "points": "+210 pts (🔥 4x)",
                "time": "6.8s"
            },
            {
                "title": "AWS Root Account MFA Removal Notice",
                "difficulty": "Hard",
                "nature": "Safe (Real Alert)",
                "user_choice": "Safe / Trust It",
                "result": "Correct",
                "points": "+230 pts (🔥 5x)",
                "time": "8.5s"
            },
            {
                "title": "Invoice HTML Smuggling Archive",
                "difficulty": "Hard",
                "nature": "Threat (HTML Smuggling)",
                "user_choice": "Report Threat",
                "result": "Correct",
                "points": "+250 pts (🔥 6x)",
                "time": "5.6s"
            }
        ]
    }
