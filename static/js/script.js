
async function analyzeQuery() {

    const query = document.getElementById("sqlQuery").value;

    const status = document.getElementById("status");
    const errorBox = document.getElementById("errorBox");
    const tokenTable = document.getElementById("tokenTable");
    const queryInfo = document.getElementById("queryInfo");

    status.className = "status";
    status.textContent = "Analyzing query...";

    errorBox.textContent = "";
    tokenTable.innerHTML = "";
    queryInfo.textContent = "";

    document.getElementById("astTree").textContent = "";
    document.getElementById("astJson").textContent = "";

    try {

        const response = await fetch("/analyze", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                query: query
            })

        });

        const result = await response.json();

        if (!response.ok || !result.success) {

            status.className = "status error";
            status.textContent = "Invalid SQL Query";

            errorBox.textContent = result.error || "Analysis failed.";

            return;
        }

        status.className = "status success";
        status.textContent = result.message;

        queryInfo.textContent =
            "Query Type: " + result.query_type;

        // Display tokens
        result.tokens.forEach(token => {

            const row = document.createElement("tr");

            [
                token.type,
                token.value,
                token.line,
                token.position
            ].forEach(value => {

                const cell = document.createElement("td");

                cell.textContent = value;

                row.appendChild(cell);

            });

            tokenTable.appendChild(row);

        });

        // Display AST tree
        document.getElementById("astTree").textContent =
            result.ast_tree;

        // Display AST JSON
        document.getElementById("astJson").textContent =
            JSON.stringify(result.ast, null, 4);

    }

    catch (error) {

        status.className = "status error";
        status.textContent = "Server Error";

        errorBox.textContent = error.message;

    }

}


function clearQuery() {

    document.getElementById("sqlQuery").value = "";

    document.getElementById("status").textContent =
        "Waiting for SQL query...";

    document.getElementById("status").className = "status";

    document.getElementById("errorBox").textContent = "";

    document.getElementById("queryInfo").textContent = "";

    document.getElementById("tokenTable").innerHTML = "";

    document.getElementById("astTree").textContent =
        "AST will appear here...";

    document.getElementById("astJson").textContent =
        "AST JSON will appear here...";
}
