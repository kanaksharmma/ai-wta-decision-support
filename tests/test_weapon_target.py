import pytest

from simulator.weapon import Weapon
from simulator.target import Target


def make_weapon(quantity=5):
    return Weapon(
        weapon_id="W1",
        name="Akash Missile",
        range_km=45,
        cost=50000,
        kill_probability=0.85,
        quantity=quantity,
    )


def make_target(distance=30, speed=250):
    return Target(
        target_id="T1",
        target_type="Drone",
        priority=7,
        distance=distance,
        speed=speed,
    )


def test_weapon_fire_reduces_quantity():
    weapon = make_weapon(quantity=3)
    fired = weapon.fire()
    assert fired is True
    assert weapon.quantity == 2


def test_weapon_fire_fails_when_out_of_ammo():
    weapon = make_weapon(quantity=0)
    fired = weapon.fire()
    assert fired is False
    assert weapon.quantity == 0


def test_target_initial_state_not_destroyed():
    target = make_target()
    assert target.destroyed is False
    assert target.threat_level == "Unknown"
    assert target.threat_score == 0.0


def test_target_time_to_impact_computed_from_speed_and_distance():
    target = make_target(distance=100, speed=1000)
    # time_to_impact = distance / speed * 3600 (seconds)
    assert target.time_to_impact == pytest.approx(360.0, abs=0.1)


def test_target_time_to_impact_is_infinite_when_stationary():
    target = make_target(distance=50, speed=0)
    assert target.time_to_impact == float("inf")


def test_target_radar_coordinates_within_expected_radius():
    target = make_target(distance=80, speed=200)
    radius = (target.x ** 2 + target.y ** 2) ** 0.5
    assert radius == pytest.approx(80, abs=0.5)
