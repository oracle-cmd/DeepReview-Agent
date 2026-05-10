import ast


class TrainingCodeVisitor(ast.NodeVisitor):

    def __init__(self):
        self.issues = []
        self.has_zero_grad = False

    def visit_Call(self, node):

        if isinstance(node.func, ast.Attribute):

            if node.func.attr == "zero_grad":
                self.has_zero_grad = True

            if node.func.attr == "step" and not self.has_zero_grad:
                self.issues.append(
                    "发现 optimizer.step() 但未检测到 optimizer.zero_grad()"
                )

            if node.func.attr == "cuda":
                self.issues.append(
                    "检测到 cuda() 调用，请确认 device 是否统一"
                )

        self.generic_visit(node)


def analyze_code(code):

    try:
        tree = ast.parse(code)

        visitor = TrainingCodeVisitor()

        visitor.visit(tree)

        return visitor.issues

    except Exception as e:
        return [f"AST 分析失败: {str(e)}"]