class ReportGenerator:
    def generate(self, oop_issues, solid_issues, ai_explanations):
        report = []

        if oop_issues:
            report.append("🔹 OOP Issues:")
            report.extend(oop_issues)

        if solid_issues:
            report.append("\n🔹 SOLID Issues:")
            report.extend(solid_issues)

        if ai_explanations:
            report.append("\n🤖 AI-Powered Explanations:")
            report.extend(ai_explanations)

        if not report:
            report.append("✅ No major code quality issues found.")

        return "\n".join(report)
