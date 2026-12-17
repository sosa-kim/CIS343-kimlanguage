<h2>Lab 3 Report: kim Parser</h2>

1. Expression Grammar
    - The expression grammar for `kim` follows Lox's recursive-descent grammar with explicit precedence levels:
   ```text
        expression -> equality ;
        equality -> comparison ( ( "!=" | "==" ) comparison )* ;
        comparison -> term ( ( ">" | ">=" | "<" | "<=" ) term )* ;
        term -> factor ( ( "-" | "+" ) factor )* ;
        factor -> unary ( ( "/" | "*" ) unary )* ;
        unary -> ( "!" | "-" ) unary 
        | primary ;
        primary -> NUMBER | STRING | "true" | "false" | "nil"
        | "(" expression ")" ;
    ```
2. 