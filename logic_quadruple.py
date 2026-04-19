import re

def generate_quadruple(expr):
    if "=" not in expr:
        return [("Error", "Invalid", "Format", "Needs =")]
    
    lhs, rhs = [part.strip() for part in expr.split("=", 1)]
    quads = []
    t_counter = 1
    
    def process_operator(regex_pattern, rhs_str, quads_list, counter):
        while re.search(regex_pattern, rhs_str):
            match = re.search(regex_pattern, rhs_str)
            t_var = f"t{counter}"
            quads_list.append((match.group(2), match.group(1), match.group(3), t_var))
            rhs_str = rhs_str[:match.start()] + t_var + rhs_str[match.end():]
            counter += 1
        return rhs_str, counter

    rhs, t_counter = process_operator(r'([a-zA-Z0-9_]+)\s*([*/])\s*([a-zA-Z0-9_]+)', rhs, quads, t_counter)
    rhs, t_counter = process_operator(r'([a-zA-Z0-9_]+)\s*([+-])\s*([a-zA-Z0-9_]+)', rhs, quads, t_counter)
    
    quads.append(("=", rhs.strip(), "-", lhs))
    
    # Format for display
    return [f"({q[0]}, {q[1]}, {q[2]}, {q[3]})" for q in quads]