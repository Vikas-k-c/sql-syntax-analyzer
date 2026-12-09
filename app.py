
from flask import Flask, render_template, request, jsonify

from compiler.lexer import tokenize
from compiler.parser import parse_sql
from compiler.ast_visualizer import generate_ast_tree

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    data = request.get_json(silent=True) or {}
    sql = data.get("query", "").strip()

    if not sql:
        return jsonify({
            "success": False,
            "error": "Please enter an SQL query."
        }), 400

    try:
        # Phase 1: Lexical Analysis
        tokens = tokenize(sql)

        # Phase 2: Syntax Analysis
        # Allow one optional trailing semicolon.
        parser_input = sql.rstrip()

        if parser_input.endswith(";"):
            parser_input = parser_input[:-1].rstrip()

        ast = parse_sql(parser_input)

        if ast is None:
            raise SyntaxError("Invalid SQL query.")

        # Phase 3: AST Visualization
        ast_tree = generate_ast_tree(ast)

        return jsonify({
            "success": True,
            "message": "SQL query is syntactically valid!",
            "query_type": ast["type"],
            "tokens": tokens,
            "ast": ast,
            "ast_tree": ast_tree
        })

    except SyntaxError as error:
        return jsonify({
            "success": False,
            "error": str(error)
        }), 400

    except Exception as error:
        app.logger.exception("SQL analysis failed")
        return jsonify({
            "success": False,
            "error": f"Analysis failed: {str(error)}"
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
