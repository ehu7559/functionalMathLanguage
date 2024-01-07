# Priorities
- Grammar: `grammard.md`
    - Cleanup/standardization for grammar with */+ options.
- Documentation: `documentation.md`
    - Full description of intended behaviors/built-in functions.
    - Inclusion of best practices into `documentation.md`
- Lexer: `lexer.md`
    - Implement tokenization
    - Possible support for type recognition for literals.
    - Additional security/idiot-proofing checks for file existence, input, etc.
- Parser
    - Lay out functions for parsing as per `grammar.md`
    - Symbol recognition
    - Expr parsing
    - Statement parsing
    - Function definition parsing (Needs some more thought)
- Interpreter
    - Non-array/set Expr evaluation
    - conditionals
    - variable scopes
    - map, fold, etc and other set/array functionality
    - function definitions
    - function calls.
- Final testing for interpreter

## Potential Future Development
- Transpiler?

- Compiler?