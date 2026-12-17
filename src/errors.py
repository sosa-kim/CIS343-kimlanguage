import sys

_had_error = False

class ParseError(RuntimeError):
    pass

def report(line: int, where: str, message: str) -> None:
    global _had_error
    print(f" [line {line}] Error{where}: {message}", file=sys.stderr)
    _had_error = True

def had_error() -> bool:
    return _had_error

class RuntimeError(Exception):
    def __init__(self, token, message):
        self.token = token
        super().__init__(message)