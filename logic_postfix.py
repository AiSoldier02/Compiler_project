import re

def generate_postfix(expr):
    if not expr: return ["Error: Empty expression"]
    
    # Tokenize the expression (handles variables, numbers, operators, and parentheses)
    tokens = re.findall(r'[a-zA-Z0-9_]+|[+/*()=-]', expr)
    
    precedence = {'=': 0, '+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    output = []
    stack = []
    
    for token in tokens:
        if token.isalnum():  # If operand
            output.append(token)
        elif token == '(':
            stack.append(token)
        elif token == ')':
            while stack and stack[-1] != '(':
                output.append(stack.pop())
            if stack: stack.pop() # Remove '('
        else: # If operator
            while stack and stack[-1] != '(' and precedence.get(stack[-1], -1) >= precedence.get(token, -1):
                output.append(stack.pop())
            stack.append(token)
            
    while stack:
        output.append(stack.pop())
        
    return ["Infix Expression:", expr, "", "Postfix Notation:", " ".join(output)]