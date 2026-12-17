<h2>Lab 5 Report: Variables</h2>

1. Design Choices
    - For accessing a variable that has not been defined is a runtime error, the interpreter reports 'Undefined variable 'name'.' with the line number.
    - Missing initializer in the declaration is allowed, 'var b' defines 'b' with the value 'nil'.
    - Redeclaration is allowed, the new value overwrites the previous one.
2. Setup Instructions
    - Python 3.8+ required
    - To run any test file: python -m src.kim test/lab5/<file_name>
3. Test Cases
    - Test 1: Variable Declaration, Access, and Assignment (test/lab5/variables.kim)
      - Input:
      ```text
         var a = "hello";
         print a;
         a = "world";
         print a;
         var b;
         print b;
      ```
      - Output: 
      ```text
         hello
         world
         nil
      ```
      - This demonstrates how we can declare 'a', then read it, assign it a new value, and when we don't use an initializer its default value is 'nil'.
    - Test 2: