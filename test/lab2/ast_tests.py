import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.tokens import Token, TokenType
from src.ast_nodes import Literal, Unary, Binary, Grouping
from src.ast_printer import AstPrinter

def main():
    printer = AstPrinter()

    # Test 1: Example from the Lab PDF: (-123) * (45.67)
    expr1 = Binary(
        Unary(Token(TokenType.MINUS, "-", None, 1), Literal(123.0)),
        Token(TokenType.STAR, "*", None, 1),
        Grouping(Literal(45.67))
    )
    print("Test 1 (Basic):")
    print(printer.print(expr1))

    # Test 2: Nested Math and Strings: 1 + (2 * 3) == "kim"
    expr2 = Binary(
        Binary(
            Literal(1.0),
            Token(TokenType.PLUS, "+", None, 1),
            Grouping(
                Binary(
                    Literal(2.0),
                    Token(TokenType.STAR, "*", None, 1),
                    Literal(3.0)
                )
            )
        ),
        Token(TokenType.EQUAL_EQUAL, "==", None, 1),
        Literal("kim")
    )
    print("Test 2 (Nested Math & Strings):")
    print(printer.print(expr2))

    # Test 3: Unary, Booleans, and Nil: !true != nil
    expr3 = Binary(
        Unary(Token(TokenType.BANG, "!", None, 1), Literal(True)),
        Token(TokenType.BANG_EQUAL, "!=", None, 1),
        Literal(None)
    )
    print("Test 3 (Unary, Booleans, Nil):")
    print(printer.print(expr3))

if __name__ == "__main__":
    main()