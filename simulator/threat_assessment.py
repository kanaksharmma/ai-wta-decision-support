class ThreatAssessment:

    TYPE_WEIGHT = {

        "Drone": 2,

        "UAV": 3,

        "Helicopter": 4,

        "Aircraft": 6,

        "Cruise Missile": 9,

        "Ballistic Missile": 10

    }

    def calculate(self, target):

        distance_score = max(
            0,
            250 - target.distance
        ) / 250

        speed_score = min(
            target.speed / 2000,
            1
        )

        type_score = (
            self.TYPE_WEIGHT.get(
                target.target_type,
                1
            )
            / 10
        )

        priority_score = target.priority / 10

        threat = (

            0.35 * priority_score

            + 0.30 * distance_score

            + 0.20 * speed_score

            + 0.15 * type_score

        )

        return round(
            threat,
            3
        )