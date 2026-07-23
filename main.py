from simulator.battlefield import Battlefield
from simulator.scenario import create_scenario

battlefield = Battlefield()

weapons, targets = create_scenario()

for weapon in weapons:
    battlefield.add_weapon(weapon)

for target in targets:
    battlefield.add_target(target)

print("===== INITIAL BATTLEFIELD =====")
battlefield.show_status()

print("\nUpdating Battlefield...\n")
battlefield.update()

battlefield.auto_assign()

print("\n===== UPDATED BATTLEFIELD =====")
battlefield.show_status()