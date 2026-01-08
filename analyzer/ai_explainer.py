class AIExplainer:
    def explain(self, issues):
        explanations = []

        for issue in issues:
            if "SRP" in issue:
                explanations.append(
                    "🧠 AI Insight: This class appears to handle multiple responsibilities. "
                    "Consider separating concerns into smaller classes to improve readability, "
                    "testability, and long-term maintainability."
                )

            elif "abstraction" in issue.lower():
                explanations.append(
                    "🧠 AI Insight: Weak abstractions can make code harder to extend. "
                    "Ensure classes represent clear real-world concepts or behaviors."
                )

            else:
                explanations.append(
                    "🧠 AI Insight: Review this design choice to ensure it aligns with clean "
                    "code and object-oriented best practices."
                )

        return explanations
