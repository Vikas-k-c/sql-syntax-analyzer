
from compiler.parser import parse_sql

query = """
SELECT name, age
FROM students
WHERE age > 20;
"""

try:
    result = parse_sql(query)
    print("SQL Query is syntactically valid!")
    print(result)

except SyntaxError as e:
    print("Syntax Error:", e)
