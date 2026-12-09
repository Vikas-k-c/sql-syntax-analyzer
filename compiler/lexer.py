
import ply.lex as lex

# SQL reserved keywords
reserved = {
    'select': 'SELECT',
    'from': 'FROM',
    'where': 'WHERE',
    'insert': 'INSERT',
    'into': 'INTO',
    'values': 'VALUES',
    'update': 'UPDATE',
    'set': 'SET',
    'delete': 'DELETE',
    'and': 'AND',
    'or': 'OR',
    'not': 'NOT',
    'null': 'NULL',
    'distinct': 'DISTINCT',
    'as': 'AS'
}

# Token definitions
tokens = [
    'IDENTIFIER',
    'NUMBER',
    'STRING',
    'COMMA',
    'SEMICOLON',
    'LPAREN',
    'RPAREN',
    'STAR',
    'EQ',
    'NE',
    'LT',
    'GT',
    'LE',
    'GE',
    'PLUS',
    'MINUS',
    'DIVIDE',
    'DOT'
] + list(reserved.values())

# Simple token rules
t_COMMA = r','
t_SEMICOLON = r';'
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_STAR = r'\*'
t_EQ = r'='
t_NE = r'<>|!='
t_LE = r'<='
t_GE = r'>='
t_LT = r'<'
t_GT = r'>'
t_PLUS = r'\+'
t_MINUS = r'-'
t_DIVIDE = r'/'
t_DOT = r'\.'

# Ignore spaces and tabs
t_ignore = ' \t\r'

# Number recognition
def t_NUMBER(t):
    r'\d+(\.\d+)?'
    t.value = float(t.value) if '.' in t.value else int(t.value)
    return t

# String recognition
def t_STRING(t):
    r"'([^'\\]|\\.|'')*'|\"([^\"\\]|\\.|\"\")*\""
    t.value = t.value[1:-1]
    return t

# Identifier and keyword recognition
def t_IDENTIFIER(t):
    r'[a-zA-Z_][a-zA-Z0-9_]*'
    t.type = reserved.get(t.value.lower(), 'IDENTIFIER')
    return t

# Single-line comments
def t_LINE_COMMENT(t):
    r'--[^\n]*'
    pass

# Multi-line comments
def t_BLOCK_COMMENT(t):
    r'/\*[\s\S]*?\*/'
    t.lexer.lineno += t.value.count('\n')
    pass

# Track line numbers
def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

# Handle invalid characters
def t_error(t):
    raise SyntaxError(
        f"Illegal character '{t.value[0]}' "
        f"at line {t.lexer.lineno}, position {t.lexpos}"
    )

# Build lexer
lexer = lex.lex()

def tokenize(sql):
    lexer.lineno = 1
    lexer.input(sql)

    result = []

    while True:
        tok = lexer.token()

        if not tok:
            break

        result.append({
            'type': tok.type,
            'value': tok.value,
            'line': tok.lineno,
            'position': tok.lexpos
        })

    return result
