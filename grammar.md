This document governs the grammar of the langauge
`_` indicates a type-annotation, only checked at runtime/compiletime depending on whether the language is interpreted or compiled. (Currently development is focused on interpretation rather than compilation)

Tokens are separated by whitespaces for style. It is not always necessary except to separate symbols/variable names from keywords.
The language is designed to ignore stylistic choices in whitespace.

```
S :             STATEMENTS
STATEMENTS:     STATEMENT ; STATEMENTS 
                ∅
STATEMENT:      define FUNCHEADER = EXPR
                let SYMBOL be ARTICLE TYPE
                let SYMBOL be ARTICLE TYPE such that ASSIGNMENT
                thus ASSIGNMENTS
ARTICLE:        a
                an
ASSIGNMENTS:    ASSIGNMENT , ASSIGNMENTS
                ASSIGNMENT
ASSIGNMENT:     SYM = EXPR
                SYM = EXPR where ASSIGNMENTS
EXPR:           ( EXPR )
                EXPR BINARYOPERATOR EXPR
                UNARYOPERATOR EXPR
                EXPR_array [ EXPR_int ]
                [ ARRAYBUILDER ]
                { SETBUILDER }
                EXPR_func(OPTEXPRS)
OPTEXPR:        EXPR AUXEXPRS
                ∅
AUXEXPRS:       , EXPR AUXEXPRS
                ∅
ARRAYBUILDER:   EXPR for SYMBOL = EXPR_int to EXPR_int
SETBUILDER:     EXPR for SYMBOL = EXPR_int to EXPR_int | EXPR_bool
BINARYOPERATOR: +
                -
                *
                /
                and
                or
                ==
                !=
                >
                >=
                <
                <=
                mod
SINGLEOPERATOR: -
                not

FUNCHEADER:     SYMBOL(SYMBOLS) : TYPEHINT -> TYPEHINT
TYPEHINT:       SYMBOL_class 
                (SYMBOLS)
SYMBOLS:        SYMBOL, SYMBOLS
                SYMBOL
                ∅
```