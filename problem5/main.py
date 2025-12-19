def parse_range(range_str):
    """Parses a range string like '10-20' into a tuple (min, max)."""
    parts = range_str.strip().split('-')
    return int(parts[0]), int(parts[1])

def merge_ranges(ranges):
    """Merges overlapping ranges."""
    if not ranges:
        return []
    
    # Sort by start value
    ranges.sort(key=lambda x: x[0])
    
    merged = []
    current_start, current_end = ranges[0]
    
    for i in range(1, len(ranges)):
        next_start, next_end = ranges[i]
        
        if next_start <= current_end + 1: # +1 to merge adjacent ranges as well (e.g. 1-5, 6-10 -> 1-10)
            current_end = max(current_end, next_end)
        else:
            merged.append((current_start, current_end))
            current_start, current_end = next_start, next_end
            
    merged.append((current_start, current_end))
    return merged

def solve():
    try:
        with open('input.txt', 'r') as f:
            lines = f.readlines()
            
        if not lines:
            print("Input file is empty.")
            return

        ranges = []
        line_idx = 0
        
        # Parse ranges until a blank line
        while line_idx < len(lines):
            line = lines[line_idx].strip()
            if not line:
                line_idx += 1
                break
            ranges.append(parse_range(line))
            line_idx += 1
            
        merged_ranges = merge_ranges(ranges)
        print(f"Merged {len(ranges)} ranges into {len(merged_ranges)} unique ranges.")
        
        total_integers_in_ranges = sum(end - start + 1 for start, end in merged_ranges)
        print(f"Total unique integers in ranges: {total_integers_in_ranges}")
            
        fresh_count = 0
        for i in range(line_idx, len(lines)):
            line = lines[i].strip()
            if not line:
                continue
            try:
                val = int(line)
                is_fresh = False
                for min_val, max_val in merged_ranges:
                    if min_val <= val <= max_val:
                        is_fresh = True
                        break
                if is_fresh:
                    fresh_count += 1
            except ValueError:
                print(f"Skipping invalid integer: {line}")
                
        print(f"Number of fresh integers: {fresh_count}")

    except FileNotFoundError:
        print("Error: input.txt not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    solve()
