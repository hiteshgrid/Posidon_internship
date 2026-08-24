from app.services.safe_scoring_engine import SafeScoringEngine

def test_higher_is_better():
    assert SafeScoringEngine().calculate_metric_score(2, 1, "higher") == 200

def test_lower_is_better():
    assert SafeScoringEngine().calculate_metric_score(0.5, 1, "lower") == 200
