import sys
from .ast_nodes import Literal, Unary, Binary, Grouping, ExpressionStmt, PrintStmt, VarStmt, Block, Variable, Assign, IfStmt, WhileStmt, Logical
from .tokens import TokenType
from .environment import Environment
from .errors import RuntimeError


class Interpreter:
    def __init__(self):
        self.environment = Environment()
        self.had_runtime_error = False

    def interpret(self, statements):
        self.had_runtime_error = False
        for stmt in statements:
            try:
                self.execute(stmt)
            except RuntimeError as e:
                self.runtime_error(e)
                break

    def execute(self, stmt):
        if isinstance(stmt, ExpressionStmt):
            self.evaluate(stmt.expression)
            return
        if isinstance(stmt, PrintStmt):
            value = self.evaluate(stmt.expression)
            print(self.stringify(value))
            return
        if isinstance(stmt, VarStmt):
            value = None
            if stmt.initializer is not None:
                value = self.evaluate(stmt.initializer)
            self.environment.define(stmt.name.lexeme, value)
            return
        if isinstance(stmt, Block):
            self.execute_block(stmt.statements, Environment(self.environment))
            return
        if isinstance(stmt, IfStmt):
            if self.is_truthy(self.evaluate(stmt.condition)):
                self.execute(stmt.then_branch)
            elif stmt.else_branch is not None:
                self.execute(stmt.else_branch)
            return
        if isinstance(stmt, WhileStmt):
            while self.is_truthy(self.evaluate(stmt.condition)):
                self.execute(stmt.body)
            return

    def execute_block(self, statements, environment):
        previous = self.environment
        try:
            self.environment = environment
            for stmt in statements:
                self.execute(stmt)
        finally:
            self.environment = previous

    def evaluate(self, expr):
        if isinstance(expr, Literal):
            return expr.value
        if isinstance(expr, Grouping):
            return self.evaluate(expr.expression)
        if isinstance(expr, Unary):
            right = self.evaluate(expr.right)
            op = expr.operator.type
            if op == TokenType.BANG:
                return not self.is_truthy(right)
            if op == TokenType.MINUS:
                self.check_number_operand(expr.operator, right)
                return -right
        if isinstance(expr, Logical):
            left = self.evaluate(expr.left)
            if expr.operator.type == TokenType.OR:
                if self.is_truthy(left):
                    return left
            else:
                if not self.is_truthy(left):
                    return left
            return self.evaluate(expr.right)
        if isinstance(expr, Binary):
            left = self.evaluate(expr.left)
            right = self.evaluate(expr.right)
            op = expr.operator.type
            if op == TokenType.PLUS:
                if isinstance(left, float) and isinstance(right, float):
                    return left + right
                if isinstance(left, str) and isinstance(right, str):
                    return left + right
                raise RuntimeError(expr.operator, "Operands must be two numbers or two strings.")
            if op == TokenType.MINUS:
                self.check_number_operands(expr.operator, left, right)
                return left - right
            if op == TokenType.STAR:
                self.check_number_operands(expr.operator, left, right)
                return left * right
            if op == TokenType.SLASH:
                self.check_number_operands(expr.operator, left, right)
                if right == 0:
                    raise RuntimeError(expr.operator, "Division by zero.")
                return left / right
            if op == TokenType.GREATER:
                self.check_number_operands(expr.operator, left, right)
                return left > right
            if op == TokenType.GREATER_EQUAL:
                self.check_number_operands(expr.operator, left, right)
                return left >= right
            if op == TokenType.LESS:
                self.check_number_operands(expr.operator, left, right)
                return left < right
            if op == TokenType.LESS_EQUAL:
                self.check_number_operands(expr.operator, left, right)
                return left <= right
            if op == TokenType.EQUAL_EQUAL:
                return self.is_equal(left, right)
            if op == TokenType.BANG_EQUAL:
                return not self.is_equal(left, right)
        if isinstance(expr, Variable):
            try:
                return self.environment.get(expr.name)
            except RuntimeError as e:
                raise RuntimeError(expr.name, str(e))
        if isinstance(expr, Assign):
            value = self.evaluate(expr.value)
            try:
                self.environment.assign(expr.name, value)
            except RuntimeError as e:
                raise RuntimeError(expr.name, str(e))
            return value

    def is_truthy(self, value):
        if value is None: return False
        if isinstance(value, bool): return value
        return True

    def is_equal(self, a, b):
        if a is None and b is None: return True
        if a is None: return False
        return a == b

    def stringify(self, value):
        if value is None: return "nil"
        if isinstance(value, bool): return "true" if value else "false"
        if isinstance(value, float) and value.is_integer():
            return str(int(value))
        return str(value)

    def check_number_operand(self, operator, operand):
        if isinstance(operand, float):
            return
        raise RuntimeError(operator, "Operand must be a number.")

    def check_number_operands(self, operator, left, right):
        if isinstance(left, float) and isinstance(right, float):
            return
        raise RuntimeError(operator, "Operands must be numbers.")

    def runtime_error(self, error):
        print(f"{error}\n[line {error.token.line}]", file=sys.stderr)
        self.had_runtime_error = True