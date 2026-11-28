import pytest

from src.models.ensemble import blend_scores, risk_tier


def test_blend_scores():
    assert blend_scores(0.8, 0.6, 0.7) == pytest.approx(0.74)


def test_invalid_weight():
    with pytest.raises(ValueError):
        blend_scores(0.8, 0.6, 1.5)


def test_risk_tier():
    assert risk_tier(0.9) == "high"
    assert risk_tier(0.6) == "medium"
    assert risk_tier(0.2) == "low"
