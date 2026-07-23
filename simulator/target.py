import random
import math


class Target:

    def __init__(
        self,
        target_id,
        target_type,
        priority,
        distance,
        speed,
    ):

        self.target_id = target_id
        self.target_type = target_type
        self.priority = priority
        self.distance = distance
        self.speed = speed

        # -------------------------
        # Battlefield Status
        # -------------------------

        self.destroyed = False

        # -------------------------
        # AI Attributes
        # -------------------------

        self.threat_score = 0.0
        self.threat_level = "Unknown"

        self.recommended_weapon = None
        self.assignment_reason = ""
        self.ai_confidence = 0.0

        # -------------------------
        # Time to Impact
        # -------------------------

        if speed > 0:
            self.time_to_impact = round(
                distance / speed * 3600,
                1
            )
        else:
            self.time_to_impact = float("inf")

        # -------------------------
        # Radar Coordinates
        # -------------------------

        angle = random.uniform(
            0,
            2 * math.pi
        )

        self.x = distance * math.cos(angle)
        self.y = distance * math.sin(angle)

    # -------------------------------------------------

    def move(self):

        if self.destroyed:
            return

        angle = math.atan2(
            self.y,
            self.x
        )

        self.x -= (
            self.speed
            * 0.05
            * math.cos(angle)
        )

        self.y -= (
            self.speed
            * 0.05
            * math.sin(angle)
        )

        self.distance = round(

            math.sqrt(

                self.x ** 2
                +
                self.y ** 2

            ),

            2

        )

        if self.speed > 0:

            self.time_to_impact = round(

                self.distance
                / self.speed
                * 3600,

                1

            )

    # -------------------------------------------------

    def __str__(self):

        status = (

            "Destroyed"

            if self.destroyed

            else "Active"

        )

        return (

            f"{self.target_id} | "

            f"{self.target_type} | "

            f"Priority {self.priority} | "

            f"Threat {self.threat_level} | "

            f"Distance {self.distance} km | "

            f"ETA {self.time_to_impact} sec | "

            f"{status}"

        )