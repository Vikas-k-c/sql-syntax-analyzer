
def generate_ast_tree(ast):
    lines = []

    def traverse(node, prefix="", is_last=True, label="ROOT"):
        if isinstance(node, dict):
            node_type = node.get("type", "Node")

            if node_type == "Identifier":
                name = node.get("name")
                node_label = f"Identifier: {name}"

            elif node_type in ("Number", "String"):
                node_label = f"{node_type}: {node.get('value')}"

            elif node_type == "BinaryExpression":
                node_label = f"Operator: {node.get('operator')}"

            elif node_type == "LogicalExpression":
                node_label = f"Logical: {node.get('operator')}"

            elif node_type == "SelectItem":
                node_label = "Select Item"

            else:
                node_label = node_type

            connector = "└── " if is_last else "├── "
            lines.append(prefix + connector + node_label)

            children = []

            for key, value in node.items():
                if key == "type":
                    continue
                if isinstance(value, (dict, list)):
                    children.append((key, value))
                elif value is not None:
                    children.append((key, value))

            new_prefix = prefix + ("    " if is_last else "│   ")

            for index, (key, value) in enumerate(children):
                last = index == len(children) - 1

                if isinstance(value, (dict, list)):
                    if isinstance(value, list):
                        lines.append(
                            new_prefix +
                            ("└── " if last else "├── ") + key
                        )
                        child_prefix = new_prefix + (
                            "    " if last else "│   "
                        )

                        for i, item in enumerate(value):
                            traverse(
                                item,
                                child_prefix,
                                i == len(value) - 1
                            )
                    else:
                        traverse(value, new_prefix, last, key)
                else:
                    lines.append(
                        new_prefix +
                        ("└── " if last else "├── ") +
                        f"{key}: {value}"
                    )

        else:
            lines.append(prefix + "└── " + str(node))

    traverse(ast)
    return "\n".join(lines)
