from analyzer.oop_checker import OOPChecker
from analyzer.solid_checker import SolidChecker
from analyzer.report_generator import ReportGenerator
from analyzer.ai_explainer import AIExplainer
from github_commenter import post_pr_comment


def read_code(file_path):
    with open(file_path, "r") as file:
        return file.read()


if __name__ == "__main__":
    code = read_code("sample_code/bad_code.py")

    oop_checker = OOPChecker()
    solid_checker = SolidChecker()
    ai_explainer = AIExplainer()
    report_generator = ReportGenerator()

    oop_issues = oop_checker.check(code)
    solid_issues = solid_checker.check(code)

    all_issues = oop_issues + solid_issues
    ai_explanations = ai_explainer.explain(all_issues)

    report = report_generator.generate(
        oop_issues,
        solid_issues,
        ai_explanations
    )

    print(report)
    post_pr_comment(report)
