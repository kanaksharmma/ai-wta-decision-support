from unittest.mock import MagicMock

from optimizer.wta_optimizer import WTAOptimizer
from simulator.weapon import Weapon
from simulator.target import Target


def make_weapon(weapon_id, range_km, kill_probability, quantity):
    return Weapon(
        weapon_id=weapon_id,
        name=weapon_id,
        range_km=range_km,
        cost=50000,
        kill_probability=kill_probability,
        quantity=quantity,
    )


def make_target(distance=30, priority=5):
    return Target(
        target_id="T1",
        target_type="Drone",
        priority=priority,
        distance=distance,
        speed=250,
    )


def build_optimizer_with_mocked_dependencies(ai_score=0.8):
    """
    Builds a WTAOptimizer with the AI model and explainer replaced by mocks,
    so tests exercise the optimizer's own scoring/filtering logic without
    needing torch, the trained GAT weights, or a slow SHAP call.
    """
    optimizer = WTAOptimizer()
    optimizer.ai = MagicMock()
    optimizer.ai.compatibility.return_value = ai_score
    optimizer.explainer = MagicMock()
    optimizer.explainer.generate.return_value = ["mocked reason"]
    return optimizer


def test_select_best_weapon_skips_out_of_range_weapons():
    optimizer = build_optimizer_with_mocked_dependencies()

    out_of_range = make_weapon("W1", range_km=10, kill_probability=0.9, quantity=5)
    in_range = make_weapon("W2", range_km=100, kill_probability=0.5, quantity=5)

    target = make_target(distance=50)

    best = optimizer.select_best_weapon([out_of_range, in_range], target)

    assert best is not None
    assert best.weapon_id == "W2"


def test_select_best_weapon_skips_weapons_with_no_ammo():
    optimizer = build_optimizer_with_mocked_dependencies()

    empty = make_weapon("W1", range_km=100, kill_probability=0.95, quantity=0)
    available = make_weapon("W2", range_km=100, kill_probability=0.5, quantity=2)

    target = make_target(distance=50)

    best = optimizer.select_best_weapon([empty, available], target)

    assert best is not None
    assert best.weapon_id == "W2"


def test_select_best_weapon_returns_none_when_no_valid_weapon():
    optimizer = build_optimizer_with_mocked_dependencies()

    out_of_range = make_weapon("W1", range_km=10, kill_probability=0.9, quantity=5)
    no_ammo = make_weapon("W2", range_km=100, kill_probability=0.9, quantity=0)

    target = make_target(distance=50)

    best = optimizer.select_best_weapon([out_of_range, no_ammo], target)

    assert best is None


def test_select_best_weapon_prefers_higher_kill_probability_when_ai_score_equal():
    optimizer = build_optimizer_with_mocked_dependencies(ai_score=0.7)

    low_pk = make_weapon("W1", range_km=100, kill_probability=0.4, quantity=5)
    high_pk = make_weapon("W2", range_km=100, kill_probability=0.95, quantity=5)

    target = make_target(distance=50)

    best = optimizer.select_best_weapon([low_pk, high_pk], target)

    assert best.weapon_id == "W2"


def test_generate_plans_returns_results_sorted_by_score_descending():
    optimizer = build_optimizer_with_mocked_dependencies(ai_score=0.6)

    weapons = [
        make_weapon("W1", range_km=100, kill_probability=0.3, quantity=5),
        make_weapon("W2", range_km=100, kill_probability=0.9, quantity=5),
        make_weapon("W3", range_km=100, kill_probability=0.6, quantity=5),
    ]

    target = make_target(distance=50)

    plans = optimizer.generate_plans(weapons, target, top_n=3)

    assert len(plans) == 3
    scores = [p["score"] for p in plans]
    assert scores == sorted(scores, reverse=True)


def test_generate_plans_respects_top_n_limit():
    optimizer = build_optimizer_with_mocked_dependencies()

    weapons = [
        make_weapon(f"W{i}", range_km=100, kill_probability=0.5, quantity=5)
        for i in range(5)
    ]

    target = make_target(distance=50)

    plans = optimizer.generate_plans(weapons, target, top_n=2)

    assert len(plans) == 2


def test_generate_plans_excludes_weapons_out_of_range_or_ammo():
    optimizer = build_optimizer_with_mocked_dependencies()

    valid = make_weapon("W1", range_km=100, kill_probability=0.5, quantity=5)
    out_of_range = make_weapon("W2", range_km=10, kill_probability=0.9, quantity=5)
    no_ammo = make_weapon("W3", range_km=100, kill_probability=0.9, quantity=0)

    target = make_target(distance=50)

    plans = optimizer.generate_plans([valid, out_of_range, no_ammo], target, top_n=3)

    assert len(plans) == 1
    assert plans[0]["weapon"].weapon_id == "W1"
