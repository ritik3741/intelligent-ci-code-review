class ReportGenerator:
    def generate(self, oop_issues, solid_issues):
        report = []

        if oop_issues:
            report.append("🔹 OOP Issues:")
            report.extend(oop_issues)

        if solid_issues:
            report.append("\n🔹 SOLID Issues:")
            report.extend(solid_issues)

        if not report:
            report.append("✅ No major code quality issues found.")

        return "\n".join(report)
