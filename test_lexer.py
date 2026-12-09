
from compiler.lexer import tokenize

query = """
SELECT name, age
FROM students
WHERE age > 20;
"""

tokens = tokenize(query)

for token in tokens:
    print(token)
