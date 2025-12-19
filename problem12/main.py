import sys

def parse_input(filename):
    with open(filename, 'r') as f:
        content = f.read()

    sections = content.strip().split('\n\n')
    
    # The last section is region definitions, the rest are shapes
    # Wait, the prompt says "First, it contains a list... Second, it contains..."
    # Usually these are separated by empty lines.
    # Let's inspect the structure more carefully.
    # The example data shows shapes separated by empty lines, then a block of regions.
    # We can detect shape blocks by the "Index:" headers.

    lines = content.splitlines()
    shapes_data = {}
    regions_data = []

    current_shape_id = None
    current_shape_lines = []
    
    # State machine or split by blank lines?
    # Let's split by double newlines to get blocks.
    blocks = content.strip().split('\n\n')
    
    for block in blocks:
        lines_in_block = block.strip().splitlines()
        first_line = lines_in_block[0]
        
        if ':' in first_line and not 'x' in first_line.split(':')[0]: # Shape definition "0:"
             # It's a shape
             if len(lines_in_block) > 1:
                shape_id = int(first_line.strip(':'))
                shape_grid = lines_in_block[1:]
                shapes_data[shape_id] = shape_grid
        elif 'x' in first_line and ':' in first_line:
            # It's seemingly a region block (or multiple regions)
            for line in lines_in_block:
                if 'x' in line:
                    # 12x5: 1 0 1 0 2 2
                    dims_part, counts_part = line.split(':')
                    w, h = map(int, dims_part.split('x'))
                    counts = list(map(int, counts_part.strip().split()))
                    regions_data.append(((w, h), counts))
    
    return shapes_data, regions_data

class Shape:
    def __init__(self, char_grid=None, coords=None):
        if coords is not None:
            self.coords = set(coords)
        elif char_grid is not None:
            self.coords = set()
            for r, row in enumerate(char_grid):
                for c, char in enumerate(row):
                    if char == '#':
                        self.coords.add((r, c))
        self.normalize()

    def normalize(self):
        if not self.coords:
            return
        min_r = min(r for r, c in self.coords)
        min_c = min(c for r, c in self.coords)
        self.coords = {(r - min_r, c - min_c) for r, c in self.coords}

    def variations(self):
        """Generates all 8 symmetries (rotations * flips)."""
        variations = []
        base = self.coords
        
        def rotate(coords):
            # Rotate 90 deg clockwise: (r, c) -> (c, -r)
            return {(c, -r) for r, c in coords}

        def flip_horiz(coords):
            # Flip horizontally: (r, c) -> (r, -c)
            return {(r, -c) for r, c in coords}
            
        curr = base
        
        seen = set()

        # Generate 4 rotations
        for _ in range(4):
            # Add current
            norm = Shape(coords=curr)
            # Serialize for uniqueness check
            sig = tuple(sorted(list(norm.coords)))
            if sig not in seen:
                variations.append(norm)
                seen.add(sig)
            
            # Add flipped version
            flipped = flip_horiz(curr)
            norm_flipped = Shape(coords=flipped)
            sig_flipped = tuple(sorted(list(norm_flipped.coords)))
            if sig_flipped not in seen:
                variations.append(norm_flipped)
                seen.add(sig_flipped)

            # Rotate for next iter
            curr = rotate(curr)
            
        return variations

    @property
    def height(self):
        if not self.coords: return 0
        return max(r for r, c in self.coords) + 1

    @property
    def width(self):
        if not self.coords: return 0
        return max(c for r, c in self.coords) + 1
    
    def cells(self):
        return self.coords

import sys
import json
import os
from concurrent.futures import ProcessPoolExecutor
import multiprocessing

# Global to hold variations in worker processes
worker_variations = None

def init_worker(variations):
    global worker_variations
    worker_variations = variations
    sys.setrecursionlimit(10000)

def process_region(task_data):
    idx, W, H, counts = task_data
    
    # Reconstruct presents_list from counts
    presents_list = []
    for shape_idx, count in enumerate(counts):
        presents_list.extend([shape_idx] * count)
        
    result = can_fit(W, H, presents_list, worker_variations)
    return idx, result

def load_state(filename='.statefile'):
    if os.path.exists(filename):
        try:
            with open(filename, 'r') as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_state(state, filename='.statefile'):
    with open(filename, 'w') as f:
        json.dump(state, f)

def solve(filename='input.txt'):
    sys.setrecursionlimit(10000)
    shapes_raw, regions = parse_input(filename)
    
    shapes = {}
    for sid, grid in shapes_raw.items():
        shapes[sid] = Shape(char_grid=grid) # Base shape

    # Pre-calculate variations for all shapes
    shape_variations = {}
    for sid, shape in shapes.items():
        shape_variations[sid] = shape.variations()

    state = load_state()
    # Ensure state keys are strings or ints? JSON keys are always strings.
    # We'll convert index to str for lookup.
    
    tasks = []
    
    print(f"Loaded state with {len(state)} results.")
    
    solved_count = 0
    
    # Identify what needs running
    for idx, (dims, counts) in enumerate(regions):
        idx_str = str(idx)
        if idx_str in state:
            if state[idx_str]:
                solved_count += 1
            continue
            
        W, H = dims
        # Prepare task
        # Only pass necessary data to avoid pickling issues with Shape objects
        tasks.append((idx, W, H, counts))

    if not tasks:
        print("All regions processed.")
        print(f"Result: {solved_count}")
        return

    print(f"Processing {len(tasks)} regions with {multiprocessing.cpu_count()} workers...")
    
    # Run in parallel
    # We pass 'shape_variations' to workers via initializer
    with ProcessPoolExecutor(max_workers=multiprocessing.cpu_count(), initializer=init_worker, initargs=(shape_variations,)) as executor:
        # executor.map takes an iterable of tasks. Each task is passed to process_region.
        # The results are yielded in the order the tasks were submitted.
        for idx, result in executor.map(process_region, tasks):
            state[str(idx)] = result
            if result:
                solved_count += 1
            
            print(f"Region {idx}: {'Fits' if result else 'Impossible'}")
            
            # Save incrementally? limiting IO
            # Save every 10 results, or if it's the last task
            if len(state) % 10 == 0 or len(tasks) == 1: # len(tasks) == 1 is a bit simplistic, better to check if all tasks are done
                save_state(state)
                
    save_state(state) # Final save
    print(f"Result: {solved_count}")

def can_fit(W, H, presents_list, variations_map):
    # Total area check
    total_area_presents = 0
    present_counts = {}
    
    # Heuristic: Sort pids by size of shape (largest first)
    # We need a stable representative for size.
    pid_to_size = {}
    
    for pid in presents_list:
        if pid not in present_counts:
            present_counts[pid] = 0
            size = len(variations_map[pid][0].cells())
            pid_to_size[pid] = size
        present_counts[pid] += 1
        total_area_presents += pid_to_size[pid]


    if total_area_presents > W * H:
        return False
    
    slack = (W * H) - total_area_presents
    
    # Sorted PIDs for heuristic
    sorted_pids = sorted(present_counts.keys(), key=lambda pid: pid_to_size[pid], reverse=True)
    
    # Precompute "first cell" (anchor offset) for every variation of every shape id
    # anchor_map[pid] = list of (shape, first_cell_r, first_cell_c)
    anchor_map = {}
    for pid in present_counts:
        anchor_map[pid] = []
        for var in variations_map[pid]:
            # Find first cell in reading order (min r, then min c)
            # Since normalized, min_r is 0.
            # So we look for cells with r=0, and take min c.
            cells = var.cells()
            candidates = [c for (r, c) in cells if r == 0]
            if not candidates:
                first_r, first_c = 0, 0 
            else:
                first_r = 0
                first_c = min(candidates)
            
            anchor_map[pid].append((var, first_r, first_c))

    grid = [[False] * W for _ in range(H)]
    
    return backtrack_counts(present_counts, slack, grid, W, H, anchor_map, sorted_pids)

def backtrack_counts(counts, slack, grid, W, H, anchor_map, sorted_pids):
    # Find first empty cell
    found = False
    empty_r, empty_c = -1, -1
    for r in range(H):
        for c in range(W):
            if not grid[r][c]:
                empty_r, empty_c = r, c
                found = True
                break
        if found:
            break
            
    if not found:
        return True # All filled
        
    # Option 1: Try placing available shapes (Largest First)
    for pid in sorted_pids:
        if counts[pid] > 0:
            # Try all variations with specific anchor
            for (shape, first_r, first_c) in anchor_map[pid]:
                origin_r = empty_r - first_r
                origin_c = empty_c - first_c
                
                if can_place(grid, W, H, origin_r, origin_c, shape):
                    place(grid, origin_r, origin_c, shape, True)
                    counts[pid] -= 1
                    
                    if backtrack_counts(counts, slack, grid, W, H, anchor_map, sorted_pids):
                        return True
                        
                    counts[pid] += 1
                    place(grid, origin_r, origin_c, shape, False)

    # Option 2: Place 1x1 slack (Hole) only if shapes didn't work
    if slack > 0:
        grid[empty_r][empty_c] = True
        if backtrack_counts(counts, slack - 1, grid, W, H, anchor_map, sorted_pids):
            return True
        grid[empty_r][empty_c] = False
                    
    return False

def can_place(grid, W, H, r, c, shape):
    for (dr, dc) in shape.cells():
        nr, nc = r + dr, c + dc
        if nr < 0 or nr >= H or nc < 0 or nc >= W:
            return False
        if grid[nr][nc]:
            return False
    return True

def place(grid, r, c, shape, val):
    for (dr, dc) in shape.cells():
        grid[r + dr][c + dc] = val

if __name__ == '__main__':
    if len(sys.argv) > 1:
        solve(sys.argv[1])
    else:
        solve()
