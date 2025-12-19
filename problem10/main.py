import sys
import re
from itertools import product

def solve_machine(line):
    # Parse line
    # Format: [.##.] (3) (1,3) ... {3,5,4,7}
    
    # Extract target config
    target_match = re.search(r'\[([\.#]+)\]', line)
    if not target_match:
        return 0 # Should not happen based on problem desc
    
    target_str = target_match.group(1)
    num_lights = len(target_str)
    # Target vector b (where # is 1, . is 0)
    # We want to match this state.
    # Note: "indicator lights are all initially off".
    # So we want A * x = b
    b = [1 if c == '#' else 0 for c in target_str]
    
    # Extract buttons
    # Buttons are in parens: (3), (1,3), etc.
    # Find all occurrences of (...)
    buttons_str = re.findall(r'\(([\d,]+)\)', line)
    
    num_buttons = len(buttons_str)
    
    # Construct Matrix A
    # Columns are buttons. Rows are lights.
    # A[i][j] = 1 if button j affects light i
    A = [[0] * num_buttons for _ in range(num_lights)]
    
    for j, btn_s in enumerate(buttons_str):
        indices = [int(x) for x in btn_s.split(',')]
        for idx in indices:
            if idx < num_lights:
                A[idx][j] = 1
                
    # Gaussian Elimination over GF(2)
    # Augmented matrix M = [A | b]
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    rows = num_lights
    cols = num_buttons
    
    pivot_row = 0
    pivots = [] # list of (row, col)
    pivot_cols = []
    
    # Forward pass (to REF)
    for c in range(cols):
        # Find pivot in column c, starting from pivot_row
        pivot = -1
        for r in range(pivot_row, rows):
            if M[r][c] == 1:
                pivot = r
                break
        
        if pivot != -1:
            # Swap rows
            M[pivot_row], M[pivot] = M[pivot], M[pivot_row]
            
            # Eliminate other rows (only below for REF, but we can do RREF for simplicity later, 
            # let's stick to standard Gaussian -> RREF)
            # Actually RREF is easier for extracting solution.
            # Let's eliminate above AND below.
            for r in range(rows):
                if r != pivot_row and M[r][c] == 1:
                    # Row XOR
                    M[r] = [x ^ y for x, y in zip(M[r], M[pivot_row])]
            
            pivots.append((pivot_row, c))
            pivot_cols.append(c)
            pivot_row += 1
            
    # Check for consistency
    # If any row is all zeros in A part but 1 in b part (last col), then no solution.
    for r in range(pivot_row, rows):
        if M[r][cols] == 1: # The last column is b
             # Check A part
            if all(x == 0 for x in M[r][:cols]):
               raise ValueError("No solution found for machine")

    # Construct Particular Solution (xp)
    # Set free variables to 0. Use pivots to solve.
    xp = [0] * cols
    for r, c in pivots:
        # Since we did full elimination (RREF-ish), the pivot row looks like [0...0 1 0...0 | val]
        # x_c = val (from the augmented column)
        xp[c] = M[r][cols]
        
    # Construct Null Space Basis
    # Free variables are columns not in pivot_cols
    free_cols = [c for c in range(cols) if c not in pivot_cols]
    null_basis = []
    
    for fc in free_cols:
        # Create a basis vector where x_fc = 1, other free vars = 0
        # Determine pivot vars depedency
        vec = [0] * cols
        vec[fc] = 1
        
        # For each pivot, check relationship.
        # Pivot equation: x_p + ... + M[r][fc]*x_fc + ... = 0  (homogeneous)
        # x_p = - M[r][fc]*x_fc = M[r][fc] * 1 (in GF2, -1 = 1)
        for r, c in pivots:
            if M[r][fc] == 1:
                vec[c] = 1
        
        null_basis.append(vec)
        
    
    # Minimize presses
    # solution x = xp + sum(c_i * basis_i)
    # Iterate all combinations of c_i
    if not null_basis:
        return sum(xp)
    
    min_presses = float('inf')
    
    for coeffs in product([0, 1], repeat=len(null_basis)):
        current_x = list(xp)
        for i, c in enumerate(coeffs):
            if c == 1:
                current_x = [x ^ y for x, y in zip(current_x, null_basis[i])]
        
        presses = sum(current_x)
        if presses < min_presses:
            min_presses = presses
            
    return min_presses

from fractions import Fraction
import math

def solve_machine_part2(line):
    # Parse line for joltage
    # Format: ... {3,5,4,7}
    
    joltage_match = re.search(r'\{([\d,]+)\}', line)
    if not joltage_match:
        return 0
        
    joltage_str = joltage_match.group(1)
    b = [int(x) for x in joltage_str.split(',')]
    num_counters = len(b)
    
    # Extract buttons (same as part 1)
    buttons_str = re.findall(r'\(([\d,]+)\)', line)
    num_buttons = len(buttons_str)
    
    # Construct Matrix A
    A = [[Fraction(0)] * num_buttons for _ in range(num_counters)]
    
    for j, btn_s in enumerate(buttons_str):
        indices = [int(x) for x in btn_s.split(',')]
        for idx in indices:
            if idx < num_counters:
                A[idx][j] = Fraction(1)
                
    # Augmented Matrix [A | b]
    M = [row[:] + [Fraction(b[i])] for i, row in enumerate(A)]
    rows = num_counters
    cols = num_buttons
    
    # Gaussian Elimination (Rational)
    pivot_row = 0
    pivots = [] # (row, col)
    pivot_cols = []
    
    for c in range(cols):
        # Find pivot
        pivot = -1
        for r in range(pivot_row, rows):
            if M[r][c] != 0:
                pivot = r
                break
        
        if pivot != -1:
            # Swap
            M[pivot_row], M[pivot] = M[pivot], M[pivot_row]
            
            # Normalize pivot row
            pivot_val = M[pivot_row][c]
            M[pivot_row] = [x / pivot_val for x in M[pivot_row]]
            
            # Eliminate other rows
            for r in range(rows):
                if r != pivot_row and M[r][c] != 0:
                    factor = M[r][c]
                    M[r] = [x - factor * y for x, y in zip(M[r], M[pivot_row])]
            
            pivots.append((pivot_row, c))
            pivot_cols.append(c)
            pivot_row += 1
            
    # Check consistency
    for r in range(pivot_row, rows):
        if M[r][cols] != 0: # b column
            if all(x == 0 for x in M[r][:cols]):
                 # No solution
                 return float('inf')

    # Find free variables
    free_cols = [c for c in range(cols) if c not in pivot_cols]
    
    # Particular solution (setting free vars to 0)
    xp = [Fraction(0)] * cols
    for r, c in pivots:
        xp[c] = M[r][cols]
        
    # Null space basis
    null_basis = []
    for fc in free_cols:
        vec = [Fraction(0)] * cols
        vec[fc] = Fraction(1)
        # Solve for pivots: x_p + ... + M[r][fc]*x_fc = 0 => x_p = -M[r][fc]
        for r, c in pivots:
            vec[c] = -M[r][fc]
        null_basis.append(vec)
        
    # Optimization
    # We need x = xp + sum(c_i * basis_i) >= 0, integers
    # Constraints: A * x = b, A >= 0, b >= 0 => x positive components are bounded by b.
    # Specifically, for any column j, and any row i where A[i][j] > 0:
    # x[j] * A[i][j] <= b[i]  (assuming other terms non-negative)
    # So x[j] <= b[i] / A[i][j].
    # Since A is 0/1 matrix, x[j] <= b[i].
    # This gives a strict upper bound for every variable.
    
    # Calculate bounds for all variables
    var_bounds = [float('inf')] * cols
    for j in range(cols):
        # Find rows affected by button j
        affected_rows = [i for i in range(rows) if A[i][j] > 0]
        if affected_rows:
            # Bound is min(b[i]) since A[i][j] is 1
            var_bounds[j] = min(b[i] for i in affected_rows)
        else:
            # Button affects no counters? Unlikely, but bound is arbitrary/infinite.
            # However, if it affects nothing, it can't help reach a target. 
            # minimizing sum means we should set it to 0.
            var_bounds[j] = 0

    if not free_cols:
        if all(x.denominator == 1 and x >= 0 for x in xp):
            return int(sum(xp))
        else:
            return float('inf')

    # Iterate free variables using strict bounds
    ranges = [range(var_bounds[fc] + 1) for fc in free_cols]
    
    # Use generator to avoid memory issues if product is large
    # Although with 3 free vars and <300 range, it's 27M, which is a bit much for pure python loop if done naively.
    # checking 27M solutions might take ~10-20 seconds per machine. 
    # But usually bounds are tighter or free vars fewer.
    # Let's verify loop performance or add simple pruning.
    
    min_presses = float('inf')
    
    # Optimization: iterate ranges but check intermediate pivot validities?
    # For now, just the loop.
    for coeffs in product(*ranges):
        # Calculate full x
        # x = xp + sum(c_i * basis_i)
        
        current_x = list(xp)
        # We can optimize this inner loop vector op
        for i, c_val in enumerate(coeffs):
            if c_val > 0:
                c_frac = Fraction(c_val)
                # Add basis vector i scaled by c_val
                # current_x += c_val * null_basis[i]
                for j in range(cols):
                    current_x[j] += c_frac * null_basis[i][j]
        
        # Validate constraints
        is_valid = True
        total_p = 0
        for j in range(cols):
            val = current_x[j]
            if val.denominator != 1 or val < 0: 
                is_valid = False
                break
            total_p += int(val)
            
        if is_valid:
            if total_p < min_presses:
                min_presses = total_p
                 
    return int(min_presses) if min_presses != float('inf') else 0

def main():
    infile = sys.argv[1] if len(sys.argv) > 1 else 'input.txt'
    total_presses_p1 = 0
    total_presses_p2 = 0
    solved_p2 = 0
    total_machines = 0
    
    with open(infile, 'r') as f:
        for line in f:
            if line.strip():
                total_machines += 1
                try:
                    res1 = solve_machine(line)
                    total_presses_p1 += res1
                except ValueError:
                    pass
                
                res2 = solve_machine_part2(line)
                if res2 != float('inf'):
                    total_presses_p2 += res2
                    solved_p2 += 1
                else:
                    print(f"Warning: Machine {total_machines} unsolved in Part 2")

    print(f"Part 1: {total_presses_p1}")
    print(f"Part 2: {total_presses_p2}")
    print(f"Solved Part 2: {solved_p2}/{total_machines}")

if __name__ == '__main__':
    main()
