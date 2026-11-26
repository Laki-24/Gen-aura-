"""
test_suite.py - Verification Tests for Progressive InboxZero
"""

import dataset
import game_logic

def test_dataset_progressive_tiers():
    scenarios = dataset.SCENARIOS
    assert len(scenarios) >= 60, f"Expected at least 60 scenarios, got {len(scenarios)}"
    
    categories = ["inbox", "chat", "files_oauth"]
    difficulties = ["Easy", "Medium", "Hard"]

    for cat in categories:
        cat_scenarios = [s for s in scenarios if s.get("category") == cat]
        assert len(cat_scenarios) >= 20, f"Category '{cat}' should have at least 20 scenarios, found {len(cat_scenarios)}"
        
        for diff in difficulties:
            tier_scenarios = [s for s in cat_scenarios if s.get("difficulty") == diff]
            assert len(tier_scenarios) >= 6, f"Category '{cat}' difficulty '{diff}' should have at least 6 scenarios, found {len(tier_scenarios)}"
            
            threats = [s for s in tier_scenarios if s.get("is_threat")]
            safe = [s for s in tier_scenarios if not s.get("is_threat")]
            assert len(threats) >= 2 and len(safe) >= 2, f"Imbalance in {cat} {diff}: {len(threats)} threats, {len(safe)} safe"

    print(f"✅ Total Scenarios: {len(scenarios)} across 3 categories and 3 progressive difficulty tiers.")

def test_progressive_deck_sampling():
    for cat in ["inbox", "chat", "files_oauth"]:
        for diff in ["Easy", "Medium", "Hard"]:
            deck = game_logic.sample_round_deck(cat, diff, num_cards=10)
            assert len(deck) == 10, f"Expected 10 cards for {cat} {diff}, got {len(deck)}"
            # Verify no duplicate IDs in the 10-card round
            ids = [c["id"] for c in deck]
            assert len(ids) == len(set(ids)), f"Duplicate card detected in {cat} {diff}"
    print("✅ Progressive 10-card deck sampling verified for all categories and tiers.")

def test_scoring_speed_and_timeout():
    threat_scen = next(s for s in dataset.SCENARIOS if s.get("is_threat") and s.get("difficulty") == "Easy")

    # Correct decision with high speed (< 8s on Easy)
    res_speed = game_logic.evaluate_decision(threat_scen, "Report Threat", elapsed_seconds=5.0, current_streak=0, difficulty="Easy")
    assert res_speed["is_correct"] is True
    assert res_speed["base_points"] == 100
    assert res_speed["speed_bonus"] == 50
    assert res_speed["total_points"] == 150
    assert res_speed["new_streak"] == 1

    # Timeout condition
    res_timeout = game_logic.evaluate_decision(threat_scen, "Timed Out", elapsed_seconds=25.0, current_streak=3, difficulty="Easy", is_timeout=True)
    assert res_timeout["is_correct"] is False
    assert res_timeout["is_timeout"] is True
    assert res_timeout["total_points"] == 0
    assert res_timeout["new_streak"] == 0
    print("✅ Speed bonus calculation and timeout mechanics verified.")

def test_judge_demo_data():
    demo = game_logic.get_judge_demo_data()
    assert "overall_score" in demo
    assert "category_metrics" in demo
    assert "recent_history" in demo
    assert len(demo["recent_history"]) >= 5
    print("✅ Judge demo telemetry verified.")

if __name__ == "__main__":
    test_dataset_progressive_tiers()
    test_progressive_deck_sampling()
    test_scoring_speed_and_timeout()
    test_judge_demo_data()
    print("\n🎉 ALL TESTS PASSED SUCCESSFULLY!")
