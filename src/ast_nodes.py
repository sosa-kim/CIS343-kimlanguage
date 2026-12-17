class Expr:
    """Base class for all expression nodes."""
    pass

class Literal(Expr):
    def __init__(self, value):
        self.value = value

class Unary(Expr):
    def __init__(self, operator, right):
        self.operator = operator
        self.right = right

class Binary(Expr):
    def __init__(self, left, operator, right):
        self.left = left
        self.operator = operator
        self.right = right

class Grouping(Expr):
    def __init__(self, expression):
        self.expression = expression

class Stmt:
    """Base class for all statement nodes."""
    pass

class ExpressionStmt(Stmt):
    def __init__(self, expression):
        self.expression = expression

class PrintStmt(Stmt):
    def __init__(self, expression):
        self.expression = expression