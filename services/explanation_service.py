from ai_model.shap_explainer import SHAPExplainer
from graph.weapon_target_graph import WeaponTargetGraphBuilder


class ExplanationService:

    def __init__(self):
        self.shap_explainer = SHAPExplainer()
        self.graph_builder = WeaponTargetGraphBuilder()

    def generate(self, weapon, target, ai_score, include_shap=True):

        reasons = []

        if ai_score > 0.90:
            reasons.append("Highest AI compatibility")

        elif ai_score > 0.75:
            reasons.append("High AI compatibility")

        if weapon.kill_probability > 0.9:
            reasons.append("High kill probability")

        if weapon.range_km >= target.distance:
            reasons.append("Target within weapon range")

        if weapon.quantity > 0:
            reasons.append("Inventory available")

        if target.threat_level == "Critical":
            reasons.append("Critical threat priority")

        if include_shap:
            top_features = self.shap_explainer.explain(weapon, target, self.graph_builder)

            for name, value in top_features[:2]:
                direction = "increased" if value > 0 else "decreased"
                reasons.append(
                    f"{name.replace('_', ' ').title()} {direction} confidence (SHAP {value:+.2f})"
                )

        return reasons