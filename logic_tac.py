import re

def generate_tac(expr):
    if "=" not in expr:
        return ["Error: Expression must contain an assignment (e.g., x = a + b * c)"]
    
    lhs, rhs = [part.strip() for part in expr.split("=", 1)]
    tac = []
    t_counter = 1
    
    # Process Multiplication and Division (*, /)
    while re.search(r'([a-zA-Z0-9_]+)\s*([*/])\s*([a-zA-Z0-9_]+)', rhs):
        match = re.search(r'([a-zA-Z0-9_]+)\s*([*/])\s*([a-zA-Z0-9_]+)', rhs)
        t_var = f"t{t_counter}"
        t_counter += 1
        tac.append(f"{t_var} = {match.group(1)} {match.group(2)} {match.group(3)}")
        rhs = rhs[:match.start()] + t_var + rhs[match.end():]
        
    # Process Addition and Subtraction (+, -)
    while re.search(r'([a-zA-Z0-9_]+)\s*([+-])\s*([a-zA-Z0-9_]+)', rhs):
        match = re.search(r'([a-zA-Z0-9_]+)\s*([+-])\s*([a-zA-Z0-9_]+)', rhs)
        t_var = f"t{t_counter}"
        t_counter += 1
        tac.append(f"{t_var} = {match.group(1)} {match.group(2)} {match.group(3)}")
        rhs = rhs[:match.start()] + t_var + rhs[match.end():]
        
    tac.append(f"{lhs} = {rhs.strip()}")
    return tac