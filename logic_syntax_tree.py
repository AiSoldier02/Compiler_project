import re

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def build_ascii_tree(node, prefix="", is_last=True, is_root=True):
    if not node: return ""
    
    result = ""
    if is_root:
        result += f"[{node.value}]\n"
    else:
        result += prefix + ("└── " if is_last else "├── ") + f"[{node.value}]\n"
    
    # Update prefix for children
    prefix += "    " if is_last else "│   "
    
    if node.left or node.right:
        if node.left:
            result += build_ascii_tree(node.left, prefix, node.right is None, False)
        if node.right:
            result += build_ascii_tree(node.right, prefix, True, False)
            
    return result

def generate_syntax_tree(expr):
    if "=" not in expr:
        return ["Error: Needs assignment (e.g., x = a + b * c)"]
    
    # 1. Convert to Postfix (Simplified for AST generation)
    tokens = re.findall(r'[a-zA-Z0-9_]+|[+/*=-]', expr)
    precedence = {'=': 0, '+': 1, '-': 1, '*': 2, '/': 2}
    postfix = []
    stack = []
    
    for t in tokens:
        if t.isalnum(): postfix.append(t)
        else:
            while stack and precedence.get(stack[-1], -1) >= precedence.get(t, -1):
                postfix.append(stack.pop())
            stack.append(t)
    while stack: postfix.append(stack.pop())
    
    # 2. Build the Tree from Postfix
    tree_stack = []
    for t in postfix:
        if t.isalnum():
            tree_stack.append(Node(t))
        else:
            node = Node(t)
            if len(tree_stack) >= 2:
                node.right = tree_stack.pop()
                node.left = tree_stack.pop()
            tree_stack.append(node)
            
    if not tree_stack: return ["Error generating tree."]
    
    root = tree_stack[0]
    
    # 3. Generate the ASCII String
    tree_string = build_ascii_tree(root)
    return ["==== SYNTAX TREE ====\n"] + [tree_string]