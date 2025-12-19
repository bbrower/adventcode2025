import sys

def solve(input_file):
    with open(input_file, 'r') as f:
        lines = [list(line.rstrip('\n')) for line in f]

    rows = len(lines)
    cols = len(lines[0]) if rows > 0 else 0

    # Find Start
    active_beams = [] # List of (r, c)
    for r in range(rows):
        for c in range(len(lines[r])):
            if lines[r][c] == 'S':
                active_beams.append((r, c))

    # Simulation
    split_count = 0
    from collections import defaultdict
    beam_counts = defaultdict(int) # (r, c) -> count of paths reaching here
    for pos in active_beams:
        beam_counts[pos] = 1
        
    total_unique_paths = 0

    while beam_counts:
        next_beam_counts = defaultdict(int)
        
        # We need to process updates to 'lines' carefully. 
        # Multiple beams might hit the same spot.
        # Visual updates should happen, but only once per cell per step?
        # Actually, it doesn't matter if we set it to '|' multiple times.

        for (r, c), count in beam_counts.items():
            # Try to move down
            nr, nc = r + 1, c
            
            if nr >= rows:
                total_unique_paths += count
                continue
                
            # Check content at target
            if nc >= len(lines[nr]): # Robustness
                continue
                
            cell = lines[nr][nc]
            
            if cell == '.':
                lines[nr][nc] = '|'
                next_beam_counts[(nr, nc)] += count
            elif cell == '|':
                # Already a path, merge/continue
                next_beam_counts[(nr, nc)] += count
            elif cell == 'S':
                 # Should not happen really, but treat as pass through
                next_beam_counts[(nr, nc)] += count
            elif cell == '^':
                # Splitter!
                # We count this split event once per *beam arriving*? 
                # "Count the number of splits that occur".
                # If 2 beams hit this splitter, does it count as 1 split or 2?
                # Usually "splits that occur" refers to the nodes.
                # But previously I counted it every time a beam hit it?
                # My previous logic: `active_beams` was a set of UNIQUE positions.
                # So if multiple beams merged into one `(r,c)` before hitting `^`, it counted as 1.
                # Here `beam_counts` aggregates paths to `(r,c)`.
                # So we are processing ONE entry for `(r, c)`.
                # So `split_count += 1` is consistent with previous logic (count distinct splitter activations per step).
                
                # However, if I want to count *total split events in all paths*, that would be `split_count += count`.
                # But the previous output "Splits: 21" suggests it's counting nodes or simple events.
                # The prompt said "count the number of splits tha occur".
                # Given I got 21 and the user didn't complain, I will stick to counting *activations* (unique splitter hits).
                # Since we iterate distinct (r,c), `split_count += 1` is correct for counting unique splitter activations *at this step*.
                # Wait. If a splitter is hit at step T, and another path hits it at step T+K?
                # My BFS processes level by level.
                # If the graph is a DAG (it is, everything moves down), we visit each node at most once effectively?
                # Actually, no. A node at row R is only reachable at step R (assuming start at 0).
                # So yes, we visit each node exactly once if reachable.
                # So `split_count += 1` is perfect.
                
                split_count += 1
                
                # Beam stops here.
                # Spawns beams at (nr, nc-1) and (nr, nc+1)
                
                # Left split
                lr, lc = nr, nc - 1
                if 0 <= lc < cols:
                    if lines[lr][lc] == '.':
                         lines[lr][lc] = '|'
                         next_beam_counts[(lr, lc)] += count
                    elif lines[lr][lc] == '|' or lines[lr][lc] == 'S': # Merge active
                         next_beam_counts[(lr, lc)] += count
                    elif lines[lr][lc] == '^':
                        next_beam_counts[(lr, lc)] += count

                # Right split
                rr, rc = nr, nc + 1
                if 0 <= rc < cols:
                    if lines[rr][rc] == '.':
                         lines[rr][rc] = '|'
                         next_beam_counts[(rr, rc)] += count
                    elif lines[rr][rc] == '|' or lines[rr][rc] == 'S':
                         next_beam_counts[(rr, rc)] += count
                    elif lines[rr][rc] == '^':
                        next_beam_counts[(rr, rc)] += count

        beam_counts = next_beam_counts

    # Output
    for line in lines:
        print("".join(line))
    print(f"Splits: {split_count}")
    print(f"Unique Paths: {total_unique_paths}")

if __name__ == '__main__':
    if len(sys.argv) > 1:
        solve(sys.argv[1])
    else:
        solve('input.txt')
