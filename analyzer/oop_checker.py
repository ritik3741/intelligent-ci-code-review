import ast

class OOPChecker:
    def check(self, code):
        tree = ast.parse(code)
        issues = []

        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                if len(node.body) < 2:
                    issues.append(
                        f"Class '{node.name}' has very few methods. "
                        "Check if abstraction is meaningful."
                    )

        return issues
