from .ast_nodes import Literal, Unary, Binary, Grouping

class AstPrinter:
    def print(self, expr):
        return self.parenthesize(expr)

    def parenthesize(self, expr):
        if isinstance(expr, Literal):
            if expr.value is None:
                return "nil"
            if isinstance(expr.value, bool):
                return str(expr.value).lower()
            if isinstance(expr.value, float):
                if expr.value.is_integer():
                    return str(int(expr.value))
                return str(expr.value)
            return str(expr.value)

        elif isinstance(expr, Grouping):
            return f"(group {self.parenthesize(expr.expression)})"

        elif isinstance(expr, Unary):
            return f"({expr.operator.lexeme} {self.parenthesize(expr.right)})"

        elif isinstance(expr, Binary):
            return f"({expr.operator.lexeme} {self.parenthesize(expr.left)} {self.parenthesize(expr.right)})"

        return "ERROR: Unknown Expression"