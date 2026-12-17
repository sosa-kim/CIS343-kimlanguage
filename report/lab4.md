<h2>Lab 4 Report: Statements and Panic-Mode Recovery</h2>

1. Design Overview
    - kim is now a statement based interpreter
    - ExpressionStmt evaluates an expression and discards the result, requires a trailing ';'.
    - PrintStmt starts with print, evaluates the following expression, prints its stringified value, and requires a trailing ';'.
    - Panic-Mode Error Recovery for when a ParseError is thrown, the parser calls synchronize(), which advances until it sees a ';' or a statement-starting keyword (print, var, if, while, etc.), then resumes parsing.
    - Grammar Changes:
      ```text
            program -> statement* EOF ;
            statement -> printStmt | exprStmt ;
            printStmt -> "print" expression ";" ;
            exprStmt -> expression ";" ;
        ```
2. Design Choices Relative to Lox
    - kim at this stage supports only print and expression statements plus panic-mode recovery. 
    - Booleans print as true/false, nil prints as nil, and whole-number floats print without .0 to match user expectations
3. Setup Instructions
    - Python 3.8+ required
    - To run files:
      - -m src.kim test/lab4/prints.kim  
      - -m src.kim test/lab4/recovery.kim
4. Test Cases
    - Test 1: Panic-Mode Error Recovery (test/lab4/recovery.kim)
      - Purpose:Verifies the parser reports syntax errors and continues parsing subsequent statements without crashing
      - Input:
      ```text
        "one"
        true;
        print 2 +
        and
        4 + 2;
        ```
      - Actual Output:
      ```text
        [line 2] Error at 'true': Expect ';' after expression.
        [line 4] Error at 'and': Expect expression.
      ```
      - '"one"' has no semicolon, so the parser reports an error when it sees 'true;', then 'print 2 +' is missing an expression, so the parser reports an error at the keyword 'and' on line 4, it synchronizes again to the semicolon at the end of '4 + 2;'. The program finishes without an unhandled exception.
      - Output matches to what is expected.
    - Test 2: Print Statements (test/lab4/prints.kim)
    - Purpose: Verifies 'print' statements work for strings, booleans, arithmetic, and nil.
    - Input:
    ```text
        print "one";
        print true;
        print 1 + 2;
        print nil;
    ```
    - Expected Output:
   ```text
      one
      true
      3
      nil
   ```
   - Actual Output:
   ```text
      one
      true
      3
      nil
   ```
   - Output matches to what is expected.
5. Known Limitations
    - Only 'print' and expression statements are supported for now.