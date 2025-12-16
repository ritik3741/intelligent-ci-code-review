from analyzer.oop_checker import OOPChecker
from analyzer.solid_checker import SolidChecker
from analyzer.report_generator import ReportGenerator
from github_commenter import post_pr_comment

def read_code(file_path):
    with open(file_path, "r") as file:
        return file.read()

if __name__ == "__main__":
    code = read_code("sample_code/bad_code.py")

    oop_checker = OOPChecker()
    solid_checker = SolidChecker()
    report_generator = ReportGenerator()

    oop_issues = oop_checker.check(code)
    solid_issues = solid_checker.check(code)

    report = report_generator.generate(oop_issues, solid_issues)

    print(report)
    post_pr_comment(report)
