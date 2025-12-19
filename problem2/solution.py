import os

def is_invalid_id(n):
    """
    Checks if an ID is invalid.
    An invalid ID is a number consisting of a sequence of digits repeated at least twice.
    Examples: 55, 6464, 123123, 123123123, 1111111.
    """
    s = str(n)
    length = len(s)
    
    # Try all possible sub-sequence lengths from 1 up to length // 2
    for sub_len in range(1, length // 2 + 1):
        # The total length must be divisible by the sub-sequence length
        if length % sub_len == 0:
            # Check if repeating the sub-sequence matches the original string
            sub_seq = s[:sub_len]
            repeats = length // sub_len
            if sub_seq * repeats == s:
                return True
                
    return False

def solve(input_str=None, verbose=True):
    if input_str is None:
        file_path = 'id.txt'
        if not os.path.exists(file_path):
            if verbose: print(f"File {file_path} not found.")
            return

        with open(file_path, 'r') as f:
            input_str = f.read().strip()

    # Split by comma
    parts = input_str.split(',')
    
    total_invalid_sum = 0
    invalid_count = 0
    
    for part in parts:
        part = part.strip()
        if not part:
            continue
            
        try:
            start_str, end_str = part.split('-')
            start = int(start_str)
            end = int(end_str)
            
            # Iterate through the range (inclusive)
            for num in range(start, end + 1):
                if is_invalid_id(num):
                    total_invalid_sum += num
                    invalid_count += 1
            
        except ValueError:
            if verbose: print(f"Skipping invalid format: {part}")

    if verbose:
        print(f"Total invalid IDs found: {invalid_count}")
        print(f"Sum of invalid IDs: {total_invalid_sum}")
        
    return total_invalid_sum

if __name__ == "__main__":
    solve()
