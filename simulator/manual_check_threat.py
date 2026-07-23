from simulator.target import Target
from simulator.threat_assessment import ThreatAssessment

engine = ThreatAssessment()

target = Target(
    "T1",
    "Cruise Missile",
    10,
    45,
    950
)

score = engine.calculate(target)

print(score)