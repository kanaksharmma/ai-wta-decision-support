from simulator.battle_engine import BattleEngine


def run_battle(weapons, targets):

    engine = BattleEngine(
        weapons,
        targets
    )

    result = engine.run()

    return result