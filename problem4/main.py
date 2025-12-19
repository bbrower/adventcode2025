def parse_grid(file_path):
    with open(file_path, 'r') as f:
        return [list(line.strip()) for line in f]

def count_surrounding_papers(grid, r, c):
    rows = len(grid)
    cols = len(grid[0])
    count = 0
    
    # Check all 8 directions
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if dr == 0 and dc == 0:
                continue
            
            nr, nc = r + dr, c + dc
            
            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr][nc] == '@':
                    count += 1
    return count

def solve(file_path):
    grid = parse_grid(file_path)
    rows = len(grid)
    cols = len(grid[0])
    total_removed = 0
    
    while True:
        to_remove = []
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '@':
                    neighbors = count_surrounding_papers(grid, r, c)
                    if neighbors < 4:
                        to_remove.append((r, c))
        
        if not to_remove:
            break
        print ("Removed ", len(to_remove))
        total_removed += len(to_remove)
        for r, c in to_remove:
            grid[r][c] = 'x'
            
    return total_removed

if __name__ == "__main__":
    result = solve("input.txt")
    print(f"Accessible papers: {result}")
