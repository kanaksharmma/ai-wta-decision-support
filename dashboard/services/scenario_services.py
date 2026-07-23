from simulator.scenario import create_scenario

from simulator.scenario_generator import (
    drone_swarm,
    missile_attack,
    air_strike,
    mixed_attack
)


def generate_scenario(name):

    if name == "Drone Swarm":
        return drone_swarm()

    elif name == "Missile Attack":
        return missile_attack()

    elif name == "Air Strike":
        return air_strike()

    elif name == "Mixed Attack":
        return mixed_attack()

    return create_scenario()