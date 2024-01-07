# FML: The Functional Mathematician Language

## Abstract
Functional Mathematician Language (FML) is an esoteric language ("esolang")
project designed to resemble/parody the style of writing found in mathematics
textbooks.

## Basic Data Types:
Basic data types will be handled pythonically wherever possible.
This
| Type      | Symbol/Token | Description                                      |
| --------- | ------------ | ------------------------------------------------ |
| Integer   | `int`        | Integer data type                                |
| String    | `string`     | String object. Implemented as bytes char-buffer. |
| Set       | `set`        | Mathematical set. A must-have for this language. |
| Array     | `array`      | Immutable array objects. Linear data structure.  |
| Mapping   | `mapping`    | Essentially a dictionary.                        |
| Function  | `function`   | Functions                                        |

Decimals/non-integers can be implemented any way the user wishes. This language
is the work of a discrete-math/crytography enthusiast, and thus does not
acknowledge the existence of such absurd concepts as non-integer reals. Those
who wish to use this language in such a blasphemous manner are free to do so
provided they implement it themselves. 

The suggested implementation is to use a string and handle it like a tuple of
integers. While slow, this allows essentially arbitrary precision.

## Basic Operations

### Mathematical Operators:
| Operation      | Symbol | Syntax          |
| -------------- | ------ | --------------- |
| Addition       | `+`    | `EXPR + EXPR`   |
| Subtraction    | `-`    | `EXPR - EXPR`   |
| Multiplication | `*`    | `EXPR * EXPR`   |
| Division       | `/`    | `EXPR / EXPR`   |
| Modulo         | `mod`  | `EXPR mod EXPR` |

### Bitwise Operators:
| Operation | Symbol | Syntax         |
| --------- | ------ | -------------- |
| and       | `&`    | `EXPR + EXPR`  |
| or        | `\|`   | `EXPR \| EXPR` |
| not       | `~`    | `~EXPR`        |
| xor       | `^`    | `EXPR ^ EXPR`  |

### Boolean Operators:
| Operation | Symbol | Syntax          | 
| --------- | ------ | --------------- |
| and       | `and`  | `EXPR and EXPR` |
| or        | `or`   | `EXPR or EXPR`  |
| not       | `not`  | `not EXPR`      |
| xor       | `xor`  | `EXPR xor EXPR` |

## Assignment Statements and "where" Clauses

### Variable Declaration 
Variables are declared via `let` statements.

**Syntax**
```
let SYMBOL be (a|an) an TYPE;
```

### Where Clauses

## Arrays
Arrays are immutable objects as is traditional with functional languages.

`let Symbol be`

## Conditionals
**TYPE:** `Expression`

`if` statements are purely functional.

### Syntax

``` 
if EXPR then EXPR else EXPR
```

## Sets and Arrays
Sets and Arrays will be defined solely through list comprehensions, maps, and
left/right folds.


## Functions!

Function definitions begin with the `define` keyword.

```
define SYM(arg, arg) : (type, type) -> (type, type) = EXPR;
```

## PARSING TREE:
- STATEMENTS
    - `let` statement (variable declaration)
    - THUS statement (update)
    - DEFINE statement (Function)
    - Function Call (function call statement)
