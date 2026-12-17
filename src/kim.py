import sys
from .scanner import Scanner
from .parser import Parser
from .ast_printer import AstPrinter
from .errors import had_error
from .tokens import TokenType


def run_file(path: str) -> None:
    try:
        with open(path, "r", encoding="utf-8") as f:
            source = f.read()
    except OSError as e:
        print(f"Could not open file {path}: {e}")
        sys.exit(74)
    run(source)
    if had_error():
        sys.exit(65)

def run_prompt() -> None:
    print(">>> kim Interactive Shell <<<")
    while True:
        try:
            line = input("> ")
            run(line)
        except KeyboardInterrupt:
            print()
            break
        except EOFError:
            print()
            break

def run(source: str) -> None:
    scanner = Scanner(source)
    tokens = scanner.scan_tokens()

    if had_error():
        return

    parser = Parser(tokens)
    expression = parser.parse()

    if had_error() or expression is None:
        return

    if parser.peek().type != TokenType.EOF:
        from .errors import report
        report(parser.peek().line, f" at '{parser.peek().lexeme}'", "Unexpected trailing token.")
        return

    printer = AstPrinter()
    print(printer.print(expression))

def main() -> None:
    args = sys.argv[1:]

    if len(args) > 1:
        print("Usage: python -m src.kim [script]")
        sys.exit(64)
    elif len(args) == 1:
        run_file(args[0])
    else:
        run_prompt()

if __name__ == "__main__":
    main()