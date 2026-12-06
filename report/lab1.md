<h2>Lab 1 Report: kim Scanner</h2>

Language Name: kim

1. Regular Expressions:
   <p>- Number Literals '[0-9]+(\.[0-9]+)?':
    <p>Matches one or moe digits, optionally followed by a decimal point and one or more digits, ex. '123', '45.67'</p>
   - String Literals '"[^"]*"': 
    <p> Matches a starting quote, any number of characters that are not quotes, and a closing quote, ex. '"hello"'</p>
   - Identifiers '[A-Za-z_][A-Za-z0-9_]*':
    <p> Starts with a letter or underscore, followed by any number of letters, digits, or underscores</p>
   <br>
2. Design Choices Relative to Lox:
   - Used standard Lox keywords
   - Single-line comments start with '//'
   - Spaces, tabs and carriage returns are ignored.
   <br></br>
3. Setup Instructions:
   - Python 3.8+ required
   - To run scanner in source-file use: python -m src.kim test/lab1/test.kim
   - To run scanner in interactive mode: python -m src.kim
   <br></br>
4. Test Cases:
   - Test 1: Valid Tokens - test/lab1/tokens_valid.kim
     - Purpose: Verifies that the scanner correctly identifies all keywords, operators, punctuation, and literals
     - Input: A file containing every single operator, keyword, number, identifier, and string example
     - Expected Output: A list of tokens with their respective types and literal values
     - Actual Output: 
         <p>LEFT_PAREN '(' None
         <p>RIGHT_PAREN ')' None
         <p>LEFT_BRACE '{' None
         <p>RIGHT_BRACE '}' None
         <p>COMMA ',' None
         <p>DOT '.' None
         <p>MINUS '-' None
         <p>PLUS '+' None
         <p>SEMICOLON ';' None
         <p>SLASH '/' None
         <p>STAR '*' None
         <p>BANG '!' None
         <p>BANG_EQUAL '!=' None
         <p>EQUAL '=' None
         <p>EQUAL_EQUAL '==' None
         <p>GREATER '>' None
         <p>GREATER_EQUAL '>=' None
         <p>LESS '<' None
         <p>LESS_EQUAL '<=' None
         <p>VAR 'var' None
         <p>FUN 'fun' None
         <p>CLASS 'class' None
         <p>IF 'if' None
         <p>ELSE 'else' None
         <p>FOR 'for' None
         <p>WHILE 'while' None
         <p>PRINT 'print' None
         <p>RETURN 'return' None
         <p>SUPER 'super' None
         <p>THIS 'this' None
         <p>TRUE 'true' None
         <p>FALSE 'false' None
         <p>NIL 'nil' None
         <p>AND 'and' None
         <p>OR 'or' None
         <p>IDENTIFIER 'some_variable' None
         <p>NUMBER '123' 123.0
         <p>NUMBER '45.67' 45.67
         <p>STRING '"kim language"' 'kim language'
         <p>EOF '' None
      - Result matches expectations
     <br></br>
   - Test 2: Lexical Errors - test/lab1/errors.kim
     - Purpose: Verifies error handling and line number tracking for unexpected characters and unterminated strings
     - Input:
       <p>@
       <p>"half way string
      - Expected Output: Two errors, pointing to line 1 for the @ and line 2 for the open unterminated string
      - Actual Output:
         <p>[line 1] Error: Unexpected character '@'.
         <p>[line 2] Error: Unterminated string.
         <p>EOF '' None
      - Result matches expectations
     <br></br>
   - Test 3: Edge Cases - test/lab1/edge_cases.kim
     - Purpose: Verifies that the scanner handles incomplete numbers, empty strings, and comments without crashing
     - Input:
         <p>1.
         <p>1.2.3
         <p>""
      
         <p>// This is a comment
      - Expected Output: 1. should be treated as a number followed by a dot, 1.2.3 should be a number, dot, and another number, "" should be an empty string and the comment should be ignored
      - Actual Output:
         <p>NUMBER '1' 1.0
         <p>DOT '.' None
         <p>NUMBER '1.2' 1.2
         <p>DOT '.' None
         <p>NUMBER '3' 3.0
         <p>STRING '""' ''
         <p>EOF '' None
      - Result matches expectation
     <br></br>
   - Test 4: Interactive Mode
     - Purpose: Ensures the interpreter remains usable after an error in interactive mode
     - Expected Output: Scanner should print the tokens and error messages with the line number without crashing
     - Input with Actual Output:
         <p>> var x - 42;
         <p>VAR 'var' None
         <p>IDENTIFIER 'x' None
         <p>MINUS '-' None
         <p>NUMBER '42' 42.0
         <p>SEMICOLON ';' None
         <p>EOF '' None
         <p>> "string
         <p>[line 1] Error: Unterminated string.
         <p>EOF '' None
         <p>> @
         <p>[line 1] Error: Unexpected character '@'.
         <p>EOF '' None
         <p>> 2 + 3;
         <p>NUMBER '2' 2.0
         <p>PLUS '+' None
         <p>NUMBER '3' 3.0
         <p>SEMICOLON ';' None
         <p>EOF '' None
     - Result matches expectations
     <br></br>
5. Known limitations:
   - Block comments not supported
   - Interactive mode scans line by line, can't read multiple line strings
       