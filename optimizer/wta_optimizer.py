from services.ai_assignment_service import AIAssignmentService
from services.explanation_service import ExplanationService


class WTAOptimizer:

    def __init__(self):

        self.ai = AIAssignmentService()
        self.explainer = ExplanationService()

    def select_best_weapon(
        self,
        weapons,
        target
    ):

        best_weapon = None
        best_score = float("-inf")
        best_ai_score = 0

        for weapon in weapons:

            if weapon.quantity <= 0:
                continue

            if weapon.range_km < target.distance:
                continue

            ai_score = self.ai.compatibility(
                weapon,
                target
            )

            threat_factor = target.priority * 10

            pk_factor = weapon.kill_probability * 30

            inventory_factor = weapon.quantity

            final_score = (

                ai_score * 50
                + threat_factor
                + pk_factor
                + inventory_factor

            )

            if final_score > best_score:

                best_score = final_score
                best_weapon = weapon
                best_ai_score = ai_score

        if best_weapon:

            best_weapon.ai_score = round(best_ai_score, 3)

            best_weapon.reason = self.explainer.generate(
                best_weapon,
                target,
                best_ai_score,
                include_shap=True
            )

        return best_weapon

    def generate_plans(self, weapons, target, top_n=3):
        """Returns top N candidate weapon assignments for a target, ranked by score.
        Only the top-ranked candidate gets a SHAP-backed explanation (expensive);
        the rest use fast rule-based reasons only.
        """
        candidates = []

        for weapon in weapons:
            if weapon.quantity <= 0:
                continue
            if weapon.range_km < target.distance:
                continue

            ai_score = self.ai.compatibility(weapon, target)
            threat_factor = target.priority * 10
            pk_factor = weapon.kill_probability * 30
            inventory_factor = weapon.quantity

            final_score = (
                ai_score * 50
                + threat_factor
                + pk_factor
                + inventory_factor
            )

            candidates.append({
                "weapon": weapon,
                "score": round(final_score, 2),
                "ai_score": round(ai_score, 3),
                "reason": self.explainer.generate(weapon, target, ai_score, include_shap=False)
            })

        candidates.sort(key=lambda c: c["score"], reverse=True)

        if candidates:
            top = candidates[0]
            top["reason"] = self.explainer.generate(
                top["weapon"], target, top["ai_score"], include_shap=True
            )

        return candidates[:top_n]