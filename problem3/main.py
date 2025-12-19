import sys

def solve_line(line: str) -> int:
    digits = [int(c) for c in line if c.isdigit()]
    
    K = 12
    if len(digits) < K:
        return None
        
    result = []
    start_index = 0
    
    for i in range(K):
        # We need to find the largest digit in the range [start_index, end_index]
        # such that we can still pick (K - 1 - i) digits after it.
        # The last possible index for the current digit is len(digits) - (K - i)
        end_index = len(digits) - (K - i)
        
        best_digit = -1
        best_idx = -1
        
        for j in range(start_index, end_index + 1):
            if digits[j] > best_digit:
                best_digit = digits[j]
                best_idx = j
            if best_digit == 9: # Optimization: 9 is the max possible digit
                break
                
        result.append(best_digit)
        start_index = best_idx + 1
        
    # Convert list of digits to integer
    num_val = 0
    for d in result:
        num_val = num_val * 10 + d
        
    return num_val

def main():
    sum = 0
    if len(sys.argv) < 2:
        filename = "input.txt"
    else:
        filename = sys.argv[1]

    try:
        with open(filename, 'r') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                result = solve_line(line)
                # print(f"{line}: {result}")
                sum += result
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")

    print(f"Sum: {sum}")

if __name__ == "__main__":
    main()
