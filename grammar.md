This document governs the grammar of the langauge

```
S :             STATEMENTS
STATEMENTS:     STATEMENT; STATEMENTS 
                ∅
STATEMENT:      define FUNCHEADER = EXPR
                let SYMBOL be ARTICLE TYPE
                let SYMBOL be ARTICLE TYPE such that ASSIGNMENT
                thus ASSIGNMENTS
ARTICLE:        a
                an
ASSIGNMENTS:    ASSIGNMENT, ASSIGNMENTS
                ASSIGNMENT
ASSIGNMENT:     SYM = EXPR
                SYM = EXPR where ASSIGNMENTS
EXPR:           (EXPR)
                EXPR BINARYOPERATOR EXPR
                UNARYOPERATOR EXPR
                EXPR_array [EXPR_int]
                [ARRAYBUILDER]
                {SETBUILDER}
                EXPR_func(EXPRS)
EXPRS:          EXPR,
                EXPR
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
                !
FUNCHEADER:     SYMBOL(SYMBOLS) : TYPEHINT -> TYPEHINT
TYPEHINT:       SYMBOL_class 
                (SYMBOLS)
SYMBOLS:        SYMBOL, SYMBOLS
                SYMBOL
                ∅
```