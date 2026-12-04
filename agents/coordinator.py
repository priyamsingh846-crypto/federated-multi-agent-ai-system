class CoordinatorAgent:

    def __init__(self):
        self.agent_weights = {
            "traffic": 0.30,
            "weather": 0.20,
            "emergency": 0.50
        }

    def calculate_score(
        self,
        traffic_result,
        weather_result,
        emergency_result
    ):
        labels = {
            "LOW": 0,
            "MEDIUM": 1,
            "HIGH": 2
        }

        traffic_score = labels[traffic_result]
        weather_score = labels[weather_result]
        emergency_score = labels[emergency_result]

        final_score = (
            traffic_score * self.agent_weights["traffic"]
            + weather_score * self.agent_weights["weather"]
            + emergency_score * self.agent_weights["emergency"]
        )

        return final_score

    def make_decision(
        self,
        traffic_result,
        weather_result,
        emergency_result
    ):
        final_score = self.calculate_score(
            traffic_result,
            weather_result,
            emergency_result
        )

        if final_score >= 1.5:
            priority = "CRITICAL"
            recommendation = "Immediate emergency response required."

        elif final_score >= 0.75:
            priority = "HIGH"
            recommendation = "High priority response recommended."

        elif final_score >= 0.35:
            priority = "MEDIUM"
            recommendation = "Monitor the situation and prepare response."

        else:
            priority = "LOW"
            recommendation = "Normal monitoring is sufficient."

        return {
            "traffic": traffic_result,
            "weather": weather_result,
            "emergency": emergency_result,
            "final_score": round(final_score, 2),
            "priority": priority,
            "recommendation": recommendation
        }


if __name__ == "__main__":

    print("======================================")
    print("COORDINATOR AI AGENT")
    print("======================================")

    coordinator = CoordinatorAgent()

    result = coordinator.make_decision(
        traffic_result="HIGH",
        weather_result="HIGH",
        emergency_result="HIGH"
    )

    print()
    print("Agent Results:")
    print("Traffic:", result["traffic"])
    print("Weather:", result["weather"])
    print("Emergency:", result["emergency"])

    print()
    print("Final Score:", result["final_score"])
    print("Final Priority:", result["priority"])
    print("Recommendation:", result["recommendation"])

    print()
    print("======================================")
    print("Coordinator Agent finished successfully.")
    print("======================================")