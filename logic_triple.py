import re

def generate_triple(expr):
    if "=" not in expr:
        return ["Error: Needs assignment"]
    
    lhs, rhs = [part.strip() for part in expr.split("=", 1)]
    triples = []
    idx = 0
    
    def process_operator(regex_pattern, rhs_str, triples_list, current_idx):
        while re.search(regex_pattern, rhs_str):
            match = re.search(regex_pattern, rhs_str)
            ref = f"({current_idx})"
            triples_list.append(f"{current_idx}: ({match.group(2)}, {match.group(1)}, {match.group(3)})")
            rhs_str = rhs_str[:match.start()] + ref + rhs_str[match.end():]
            current_idx += 1
        return rhs_str, current_idx

    rhs, idx = process_operator(r'([a-zA-Z0-9_\(\)]+)\s*([*/])\s*([a-zA-Z0-9_\(\)]+)', rhs, triples, idx)
    rhs, idx = process_operator(r'([a-zA-Z0-9_\(\)]+)\s*([+-])\s*([a-zA-Z0-9_\(\)]+)', rhs, triples, idx)
    
    triples.append(f"{idx}: (=, {lhs}, {rhs.strip()})")
    return triples