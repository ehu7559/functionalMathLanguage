#Import the match/search capability from regular expression module
from re import match as rematch

FAIL_REASON = None
PATTERNS = [ "\s+", #Match any whitespace
        "[\(\)\[\]\{\},;:\\\.\|/]", #Easy single-character tokens
        "-?0b[01]+", #Binary literal. This stops parsing if an invalid digit occurs, but that's funny so I'm keeping it.
        "-?0x[0-9a-fA-F]+", #Hex literal
        "-?\d+", #Decimal integer literal. As noted in the documentation, the language standard only recognizes integers.
        "->", #Right-arrow.
        "[<>!\+\*=\-]=?", #Things that can be suffixed with = (<, >, !, *, +, -)
        "#[^\n]+$", #In-line comments. This goes until end of line.
        "\"(\\\"|[^\"])*\"?", #Double-quoted strings. Does not accept unnecessary escape strings. If line ends before quotes closed, just goes to end of line.
        "\'(\\\'|[^\'])*\'?", #Single-quoted strings. Does not accept unnecessary escape strings. If line ends before quotes closed, just goes to end of line.
        "[A-Za-z0-9_]+" #Variable names, keywords, etc.
    ]
#TODO: Change reading to yield line by line as a memory optimization.
def readFile(filepath: str):
    with open(filepath, "r") as f:
        return [l.strip() for l in f.readlines()]

def tokenizeLine(line : str) -> list:
    linetokens = []
    while line:
        toklen = nextToken(line)
        if toklen is None: 
            FAIL_REASON = f"Unrecognized token, char '{line}'"
            print(f"DEBUG: {FAIL_REASON}")
            return None #Errors out and returns None if unrecognized token found.
        
        tok = line[:toklen]
        line = line[toklen:] #Remove token from line string
        #Ignore whitespace tokens
        if rematch("^\s+$", tok): continue
        linetokens.append(tok) # Append token to list.
        print(f"Token: {tok}")
    return linetokens

def nextToken(line : str) -> int:
    '''
    Given a line of text, returns the length of the next token.
    Does not classify tokens.
    If no valid token found, returns None (detect unrecognized token error.)
    '''
    for p in PATTERNS:
        m = rematch(p, line)
        if m: 
            print(p)
            return m.end()
    return None

def tokenizeFile(filename : str):
    '''
    Given a filename, returns the list of tokens.
    '''
    lines = readFile(filename)
    output = []
    for l in lines:
        ltoks = tokenizeLine(l)
        if ltoks is None: return None #Consistent error handling without raising an exception. See FAIL_REASON.
        output += ltoks
    return output