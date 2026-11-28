from src.dataset.explore import class_balance


def test_class_balance():
    counts = {"car": 75, "pedestrian": 25}
    balance = class_balance(counts)
    assert balance["car"] == 0.75
    assert balance["pedestrian"] == 0.25


def test_class_balance_empty():
    assert class_balance({}) == {}
