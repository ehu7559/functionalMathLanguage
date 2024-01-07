#Lexer for Functional Math Language
WHITESPACE = " \n\t"
DIGITS = "0123456789"
HEXDIGITS = "0123456789abcdef"
BINDIGITS = "01"
def readFile(filepath: str):
    with open(filepath, "r") as f:
        return [l.strip() for l in f.readlines()]

def tokenizeLine(line : str) -> list[str]:
    linetokens = []
    line = line.strip() #Redundant but not awful.
    while line: 
        tok, line = nextToken(line)
        line = line.lstrip()
        linetokens.append(tok)
    return linetokens

def nextToken(line: str) ->tuple(str, str):
    if len(line) == 0: raise Exception("LexError: Cannot Lex Token From Empty String")
    #Simple Operators
    if line[0] in "()[]}{+*/,;.": return (line[0], line[1:])
    if line[0] == "-":
        #Escape case
        if len(line) == 1 or line[1] not in "1234567890": return ("-", line[1:])
        #Seek 
        ptr = 1
        while ptr < len(line)  and line[ptr] in "0123456789": ptr += 1
        return (line[:ptr], line[ptr:])
    
    #Parse Hex
    if line.startswith("0x"):
        pass
    #Digraph operators/comparators
    if line[0] in "<>=!":
        if line.startswith("<="): return ("<=", line[2:])
        if line.startswith("=>"): return ("<=", line[2:])
        if line.startswith("!="): return ("<=", line[2:])
        if line.startswith("=="): return ("<=", line[2:])
        if line[0] in "<=>":       return (line[0], line[1:])
        raise Exception(f"LexError: Invalid Token '{line[0]}'") 
    
    #Parse hex

    #Parse

    #Parse Strings:

    #Parse Symbols/Words
    raise Exception(f"LexError: Invalid character: {line[0]}")

def tokenizeFile(filepath):
    toks = []
    for l in readFile(filepath):
        toks.extend(tokenizeLine(l))
    return toks