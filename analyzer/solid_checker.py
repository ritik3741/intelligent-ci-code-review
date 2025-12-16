import ast

class SolidChecker:
    def check(self, code):
        tree = ast.parse(code)
        issues = []

        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                method_count = len(
                    [n for n in node.body if isinstance(n, ast.FunctionDef)]
                )

                if method_count > 3:
                    issues.append(
                        f"Class '{node.name}' may violate SRP "
                        "(too many responsibilities)."
                    )

        return issues
