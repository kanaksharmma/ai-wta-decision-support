import pytest

from simulator.target import Target
from simulator.threat_assessment import ThreatAssessment


def make_target(target_type="Drone", priority=5, distance=100, speed=200):
    return Target(
        target_id="T1",
        target_type=target_type,
        priority=priority,
        distance=distance,
        speed=speed,
    )


def test_threat_score_is_between_zero_and_one():
    engine = ThreatAssessment()
    target = make_target()
    score = engine.calculate(target)
    assert 0.0 <= score <= 1.0


def test_closer_target_scores_higher_than_farther_target_all_else_equal():
    engine = ThreatAssessment()

    close_target = make_target(distance=20)
    far_target = make_target(distance=200)

    close_score = engine.calculate(close_target)
    far_score = engine.calculate(far_target)

    assert close_score > far_score


def test_higher_priority_target_scores_higher_all_else_equal():
    engine = ThreatAssessment()

    high_priority = make_target(priority=10)
    low_priority = make_target(priority=1)

    assert engine.calculate(high_priority) > engine.calculate(low_priority)


def test_ballistic_missile_scores_higher_than_drone_all_else_equal():
    engine = ThreatAssessment()

    missile = make_target(target_type="Ballistic Missile")
    drone = make_target(target_type="Drone")

    assert engine.calculate(missile) > engine.calculate(drone)


def test_unknown_target_type_falls_back_to_default_weight():
    engine = ThreatAssessment()
    target = make_target(target_type="Unknown Type")
    # Should not raise, and should still return a valid score
    score = engine.calculate(target)
    assert 0.0 <= score <= 1.0
