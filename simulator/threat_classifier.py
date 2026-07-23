class ThreatClassifier:

    def classify(self, score):

        if score >= 0.85:
            return "Critical"

        elif score >= 0.70:
            return "High"

        elif score >= 0.50:
            return "Medium"

        else:
            return "Low"