from simulator.threat_assessment import ThreatAssessment
from simulator.threat_classifier import ThreatClassifier
from optimizer.wta_optimizer import WTAOptimizer


class BattleEngine:

    def __init__(self, weapons, targets):

        self.weapons = weapons
        self.targets = targets

        self.assessor = ThreatAssessment()
        self.classifier = ThreatClassifier()
        self.optimizer = WTAOptimizer()

        self.logs = []
        self.recommendations = []

    def run(self):

        self.logs.clear()
        self.recommendations.clear()

        destroyed = 0

        for target in self.targets:

            target.threat_score = self.assessor.calculate(target)
            target.threat_level = self.classifier.classify(
                target.threat_score
            )

            if target.destroyed:
                continue

            weapon = self.optimizer.select_best_weapon(
                self.weapons,
                target
            )

            if weapon is None:

                self.logs.append(
                    f"[FAILED] No suitable weapon available for {target.target_id}"
                )

                continue

            weapon.fire()

            target.destroyed = True
            destroyed += 1

            # -----------------------------
            # Save AI decision
            # -----------------------------

            target.recommended_weapon = weapon.name

            target.ai_confidence = round(
                weapon.kill_probability * 100,
                2
            )

            target.assignment_reason = (
                f"{weapon.name} selected because it is "
                f"within range, has high kill probability "
                f"({target.ai_confidence}%), and provides "
                f"the best overall assignment score."
            )

            recommendation = {

                "Target": target.target_id,

                "Type": target.target_type,

                "Threat Score": round(
                    target.threat_score,
                    3
                ),

                "Threat Level": target.threat_level,

                "Weapon": target.recommended_weapon,

                "Confidence (%)": target.ai_confidence,

                "ETA (sec)": target.time_to_impact,

                "Reason": target.assignment_reason

            }

            self.recommendations.append(
                recommendation
            )

            self.logs.append(

                f"[SUCCESS] {weapon.name} intercepted "
                f"{target.target_id} "
                f"({target.threat_level})"

            )

        return {

            "destroyed": destroyed,

            "active": len(self.targets) - destroyed,

            "recommendations": self.recommendations,

            "logs": self.logs

        }