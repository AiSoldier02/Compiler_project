import re

def generate_indirect_triple(expr):
    if "=" not in expr:
        return ["Error: Needs assignment (e.g., x = a + b)"]
    
    lhs, rhs = [part.strip() for part in expr.split("=", 1)]
    triples = []
    idx = 0
    
    def process_operator(regex_pattern, rhs_str, triples_list, current_idx):
        while re.search(regex_pattern, rhs_str):
            match = re.search(regex_pattern, rhs_str)
            ref = f"({current_idx})"
            # Add triple to list
            triples_list.append(f"{current_idx}: ({match.group(2)}, {match.group(1)}, {match.group(3)})")
            rhs_str = rhs_str[:match.start()] + ref + rhs_str[match.end():]
            current_idx += 1
        return rhs_str, current_idx

    # Process * and / first
    rhs, idx = process_operator(r'([a-zA-Z0-9_\(\)]+)\s*([*/])\s*([a-zA-Z0-9_\(\)]+)', rhs, triples, idx)
    # Process + and - next
    rhs, idx = process_operator(r'([a-zA-Z0-9_\(\)]+)\s*([+-])\s*([a-zA-Z0-9_\(\)]+)', rhs, triples, idx)
    
    triples.append(f"{idx}: (=, {lhs}, {rhs.strip()})")
    
    # Format as Indirect Triples (Pointers -> Triples)
    indirect_triples = []
    indirect_triples.append("Pointer   ->   Triple Instruction")
    indirect_triples.append("-" * 35)
    
    base_address = 100
    for i, t in enumerate(triples):
        indirect_triples.append(f"({base_address + i})     ->     {t}")
        
    return indirect_triples