def parse_input(file_path):
    with open(file_path, 'r') as f:
        lines = f.read().splitlines()

    if not lines:
        return []

    # Pad lines to ensure they are all the same length
    max_len = max(len(line) for line in lines)
    lines = [line.ljust(max_len) for line in lines]

    block_ranges = []
    in_block = False
    start_col = 0
    
    for col_idx in range(max_len):
        is_empty = True
        for row_idx in range(len(lines)):
            if lines[row_idx][col_idx] != ' ':
                is_empty = False
                break
        
        if not is_empty:
            if not in_block:
                in_block = True
                start_col = col_idx
        else:
            if in_block:
                in_block = False
                block_ranges.append((start_col, col_idx))
                
    if in_block:
        block_ranges.append((start_col, max_len))

    parsed_problems = []
    
    for start, end in block_ranges:
        problem_lines = []
        for line in lines:
            # IMPORTANT: Do not strip() here. We need the relative positions.
            segment = line[start:end]
            problem_lines.append(segment)
        parsed_problems.append(problem_lines)
        
    return parsed_problems

def solve_problem(problem_lines):
    if not problem_lines:
        return 0
        
    width = len(problem_lines[0])
    numbers = []
    operator = None
    
    # Process columns from Right to Left
    for col in range(width - 1, -1, -1):
        num_str = ""
        for line in problem_lines:
            char = line[col]
            if char.isdigit():
                num_str += char
            elif char in ('+', '*', '-', '/'):
                operator = char
        
        if num_str:
            numbers.append(int(num_str))
            
    # The problem description implies we have a set of numbers and ONE operator for the problem.
    # "The symbol at the bottom of the problem is still the operator to use."
    
    if not operator:
        print("Warning: No operator found in block.")
        return 0
        
    if operator == '+':
        return sum(numbers)
    elif operator == '*':
        result = 1
        for n in numbers:
            result *= n
        return result
    else:
        print(f"Unknown operator: {operator}")
        return 0

def main():
    problems = parse_input('input.txt')
    total_sum = 0
    for i, p in enumerate(problems):
        result = solve_problem(p)
        print(f"Problem {i+1}: Result = {result}")
        total_sum += result
        
    print(f"Total Sum: {total_sum}")

if __name__ == "__main__":
    main()
