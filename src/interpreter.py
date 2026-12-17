import sys
from .ast_nodes import Literal, Unary, Binary, Grouping, ExpressionStmt, PrintStmt, VarStmt, Block, Variable, Assign, IfStmt, WhileStmt, Logical, FunctionStmt, ReturnStmt, Call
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
            except ReturnSignal:
                print("Can't return from top-level code.", file=sys.stderr)
                self.had_runtime_error = True
                break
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
        if isinstance(stmt, FunctionStmt):
            func = KimFunction(stmt, self.environment)
            self.environment.define(stmt.name.lexeme, func)
            return
        if isinstance(stmt, ReturnStmt):
            value = None
            if stmt.value is not None:
                value = self.evaluate(stmt.value)
            raise ReturnSignal(value)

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
            if op == TokenType.PERCENT:
                self.check_number_operands(expr.operator, left, right)
                if right == 0:
                    raise RuntimeError(expr.operator, "Division by zero.")
                return left % right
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
        if isinstance(expr, Call):
            callee = self.evaluate(expr.callee)
            args = [self.evaluate(a) for a in expr.arguments]
            if not isinstance(callee, KimFunction):
                raise RuntimeError(expr.paren, "Can only call functions.")
            if len(args) != callee.arity():
                raise RuntimeError(expr.paren,
                                   f"Expected {callee.arity()} arguments but got {len(args)}.")
            return callee.call(self, args)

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

class ReturnSignal(Exception):
    def __init__(self, value):
        self.value = value

class KimFunction:
    def __init__(self, declaration, closure):
        self.declaration = declaration
        self.closure = closure

    def arity(self):
        return len(self.declaration.params)

    def call(self, interpreter, arguments):
        environment = Environment(self.closure)
        for param, arg in zip(self.declaration.params, arguments):
            environment.define(param.lexeme, arg)
        try:
            interpreter.execute_block(self.declaration.body, environment)
        except ReturnSignal as r:
            return r.value
        return None

    def __str__(self):
        return f"<fn {self.declaration.name.lexeme}>"