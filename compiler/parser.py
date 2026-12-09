
import ply.yacc as yacc

from compiler.lexer import tokens, lexer

# Operator precedence
precedence = (
    ('left', 'OR'),
    ('left', 'AND'),
    ('right', 'NOT'),
    ('nonassoc', 'EQ', 'NE', 'LT', 'GT', 'LE', 'GE'),
    ('left', 'PLUS', 'MINUS'),
    ('left', 'STAR', 'DIVIDE'),
)

# -----------------------------
# SELECT STATEMENT
# -----------------------------

def p_statement_select(p):
    'statement : SELECT distinct_opt select_list FROM identifier where_opt'
    p[0] = {
        'type': 'SELECT',
        'distinct': p[2],
        'columns': p[3],
        'table': p[5],
        'where': p[6]
    }


def p_distinct_opt(p):
    '''distinct_opt : DISTINCT
                    | empty'''
    p[0] = True if p[1] == 'DISTINCT' else False


def p_select_list_star(p):
    'select_list : STAR'
    p[0] = [{'type': 'Wildcard'}]


def p_select_list_items(p):
    'select_list : select_items'
    p[0] = p[1]


def p_select_items_single(p):
    'select_items : select_item'
    p[0] = [p[1]]


def p_select_items_multiple(p):
    'select_items : select_items COMMA select_item'
    p[0] = p[1] + [p[3]]


def p_select_item(p):
    'select_item : expression alias_opt'
    p[0] = {
        'type': 'SelectItem',
        'expression': p[1],
        'alias': p[2]
    }


def p_alias_opt(p):
    '''alias_opt : AS IDENTIFIER
                 | empty'''
    p[0] = p[2] if len(p) == 3 else None


# -----------------------------
# INSERT STATEMENT
# -----------------------------

def p_statement_insert(p):
    'statement : INSERT INTO identifier LPAREN identifier_list RPAREN VALUES LPAREN value_list RPAREN'
    p[0] = {
        'type': 'INSERT',
        'table': p[3],
        'columns': p[5],
        'values': p[9]
    }


def p_value_list(p):
    'value_list : expression_list'
    p[0] = p[1]


# -----------------------------
# UPDATE STATEMENT
# -----------------------------

def p_statement_update(p):
    'statement : UPDATE identifier SET assignments where_opt'
    p[0] = {
        'type': 'UPDATE',
        'table': p[2],
        'assignments': p[4],
        'where': p[5]
    }


def p_assignments_single(p):
    'assignments : assignment'
    p[0] = [p[1]]


def p_assignments_multiple(p):
    'assignments : assignments COMMA assignment'
    p[0] = p[1] + [p[3]]


def p_assignment(p):
    'assignment : identifier EQ expression'
    p[0] = {
        'type': 'Assignment',
        'column': p[1],
        'value': p[3]
    }


# -----------------------------
# DELETE STATEMENT
# -----------------------------

def p_statement_delete(p):
    'statement : DELETE FROM identifier where_opt'
    p[0] = {
        'type': 'DELETE',
        'table': p[3],
        'where': p[4]
    }


# -----------------------------
# COMMON RULES
# -----------------------------

def p_where_opt(p):
    '''where_opt : WHERE condition
                 | empty'''
    p[0] = p[2] if len(p) == 3 else None


def p_condition_expression(p):
    'condition : expression'
    p[0] = p[1]


def p_condition_binary(p):
    '''condition : condition AND condition
                 | condition OR condition'''
    p[0] = {
        'type': 'LogicalExpression',
        'operator': p[2],
        'left': p[1],
        'right': p[3]
    }


def p_condition_not(p):
    'condition : NOT condition'
    p[0] = {
        'type': 'NotExpression',
        'value': p[2]
    }


def p_condition_group(p):
    'condition : LPAREN condition RPAREN'
    p[0] = p[2]


# -----------------------------
# EXPRESSIONS
# -----------------------------

def p_expression_binary(p):
    '''expression : expression PLUS expression
                  | expression MINUS expression
                  | expression STAR expression
                  | expression DIVIDE expression
                  | expression EQ expression
                  | expression NE expression
                  | expression LT expression
                  | expression GT expression
                  | expression LE expression
                  | expression GE expression'''
    p[0] = {
        'type': 'BinaryExpression',
        'operator': p[2],
        'left': p[1],
        'right': p[3]
    }


def p_expression_identifier(p):
    'expression : identifier'
    p[0] = {
        'type': 'Identifier',
        'name': p[1]
    }


def p_expression_number(p):
    'expression : NUMBER'
    p[0] = {
        'type': 'Number',
        'value': p[1]
    }


def p_expression_string(p):
    'expression : STRING'
    p[0] = {
        'type': 'String',
        'value': p[1]
    }


def p_expression_null(p):
    'expression : NULL'
    p[0] = {'type': 'Null'}


def p_expression_group(p):
    'expression : LPAREN expression RPAREN'
    p[0] = p[2]


def p_expression_qualified_identifier(p):
    'expression : identifier DOT identifier'
    p[0] = {
        'type': 'QualifiedIdentifier',
        'table': p[1],
        'column': p[3]
    }


def p_identifier(p):
    'identifier : IDENTIFIER'
    p[0] = p[1]


def p_identifier_list_single(p):
    'identifier_list : identifier'
    p[0] = [p[1]]


def p_identifier_list_multiple(p):
    'identifier_list : identifier_list COMMA identifier'
    p[0] = p[1] + [p[3]]


def p_expression_list_single(p):
    'expression_list : expression'
    p[0] = [p[1]]


def p_expression_list_multiple(p):
    'expression_list : expression_list COMMA expression'
    p[0] = p[1] + [p[3]]


def p_empty(p):
    'empty :'
    p[0] = None


# -----------------------------
# ERROR HANDLING
# -----------------------------

def p_error(p):
    if p:
        raise SyntaxError(
            f"Unexpected token '{p.value}' "
            f"({p.type}) at line {p.lineno}, "
            f"position {p.lexpos}"
        )
    else:
        raise SyntaxError("Unexpected end of SQL query")


# Build parser
parser = yacc.yacc(
    start='statement',
    debug=False,
    write_tables=False
)



def parse_sql(sql):
    sql = sql.strip()

    if sql.endswith(";"):
        sql = sql[:-1].rstrip()

    if not sql:
        raise SyntaxError("Empty SQL query")

    lexer.lineno = 1
    return parser.parse(sql, lexer=lexer)
