<h2>Lab 2 Report: kim AST Printer</h2>

1. Syntactic Grammar Design:
    - I chose to adapt Lox's expression grammar for kim. This grammar handles literals, unary operations, binary operations, and grouping. The grammar uses standard BNF notation.
        ```text
        expression     -> literal
                        | unary
                        | binary
                        | grouping ;
        
        literal        -> NUMBER | STRING | "true" | "false" | "nil" ;
        grouping       -> "(" expression ")" ;
        unary          -> ( "-" | "!" ) expression ;
        binary         -> expression operator expression ;
        operator       -> "==" | "!=" | "<" | "<=" | ">" | ">=" | "+" | "-" | "*" | "/" ;
        ```
2. Design Choices Relative to Lox:
    - I kept Lox's standard expression grammar because it cleanly represents operator precedence through the AST structure. The supported literals are Numbers (floats), Strings, Booleans, and Nil.
3. Setup instructions:
    - Python 3.8+ required.
    - To run tests: python test/lab2/ast_tests.py
4. Test Cases:
    1. Test 1: Basic Unary, Binary, and Grouping
        - Purpose: Verifies that the AST correctly handles a unary minus, binary multiplication, and a grouping node.
        - Hard-coded AST: Binary(Unary(MINUS, 123), STAR, Grouping(45.67))
        - Expected Output: (* (- 123) (group 45.67))
        - Actual Output: 
            ```text
                Test 1 (Basic):
                (* (- 123) (group 45.67))
          ```
        - Result matches expectation
   2. Test 2: Nested Math and Strings
        - Purpose: Verifies nested expressions, groupings, and the string literal type.
        - Hard-coded AST: Binary(Binary(1, PLUS, Grouping(Binary(2, STAR, 3))), EQUAL_EQUAL, "kim")
        - Expected Output: (== (+ 1 (group (* 2 3))) kim)
        - Actual Output:
            ```text
               Test 2 (Nested Math & Strings):
               (== (+ 1 (group (* 2 3))) kim)
            ```
        - Result matches expectation
   3. Test 3: Unary, Booleans, and Nil
        - Purpose: Verifies the unary '!' operator, boolean literals, and the 'nil' literal type.
        - Hard-coded AST: Binary(Unary(BANG, true), BANG_EQUAL, nil)
        - Expected Output: (!= (! true) nil)
        - Actual Output:
            ```text
               Test 3 (Unary, Booleans, Nil):
               (!= (! true) nil)
            ```
        - Result matches expectation
5. Known limitations:
    - Printer does not check for semantic correctness, it only shows an error when an unrecognized node type is passed in
    - Logical expressions are not included