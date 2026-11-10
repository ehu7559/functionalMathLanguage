# functionalMathLanguage
My Esolang Project

## Description:

Functional Math Language is an esoteric programming language based on mathematical proofs. It is a deeply unserious language and should not be used for anything.

## Documentation:

See `grammar.md` for a work-in-progress context-free grammar.

I'm doing this in my free time and when my motivation permits.

## Design Choices:
1.  

## Implementation Guidelines:
1. The language is functional by design. Behavior with side effects should be avoided when possible.
    This does not apply to some basic system functionality.

2. The language's notation/syntax should be modeled off of mathematical notation. 

3. Ambiguity in code due to the syntax rules should not default to a documented standard.  
Instead, the correct course of action is to punish ambiguity through randomness during parsing/interpretation. While the order of operations is important, associativity should not be assumed.

4. 