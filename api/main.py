from fastapi import FastAPI
from pydantic import BaseModel
from optimizer.wta_optimizer import WTAOptimizer
from simulator.weapon import Weapon
from simulator.target import Target
from simulator.threat_assessment import ThreatAssessment

app = FastAPI(title="WTA Decision Support API")
optimizer = WTAOptimizer()
threat_assessor = ThreatAssessment()

class WeaponIn(BaseModel):
    weapon_id: str
    name: str
    range_km: float
    cost: float
    kill_probability: float
    quantity: int

class TargetIn(BaseModel):
    target_id: str
    target_type: str
    priority: float
    distance: float
    speed: float

@app.post("/assign")
def assign(weapons: list[WeaponIn], target: TargetIn):
    weapon_objs = [Weapon(**w.dict()) for w in weapons]

    target_obj = Target(**target.dict())
    target_obj.threat_score = threat_assessor.calculate(target_obj)

    plans = optimizer.generate_plans(weapon_objs, target_obj)

    return {"plans": [
        {
            "weapon": p["weapon"].name,
            "score": p["score"],
            "ai_score": p["ai_score"],
            "reason": p["reason"]
        }
        for p in plans
    ]}