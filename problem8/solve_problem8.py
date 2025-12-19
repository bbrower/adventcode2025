import math
import sys

def solve():
    if len(sys.argv) < 2:
        print("Usage: python3 solve_problem8.py <input_file>")
        return

    filename = sys.argv[1]
    
    try:
        with open(filename, 'r') as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return

    boxes = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        parts = line.split(',')
        if len(parts) == 3:
            boxes.append(tuple(map(int, parts)))

    if not boxes:
        print("No valid junction boxes found.")
        return

    # Calculate distances between all pairs
    edges = []
    n = len(boxes)
    for i in range(n):
        for j in range(i + 1, n):
            b1 = boxes[i]
            b2 = boxes[j]
            dist = math.sqrt((b1[0] - b2[0])**2 + (b1[1] - b2[1])**2 + (b1[2] - b2[2])**2)
            edges.append((dist, i, j))

    # Sort edges by distance
    edges.sort(key=lambda x: x[0])

    # Union-Find
    parent = list(range(n))
    def find(i):
        if parent[i] == i:
            return i
        parent[i] = find(parent[i])
        return parent[i]

    def union(i, j):
        root_i = find(i)
        root_j = find(j)
        if root_i != root_j:
            parent[root_i] = root_j
            return True
        return False

    # Process 10 shortest connections
    # Note: connect pairs "as close together as possible"
    # "After connecting them... process continues"
    # "After making the ten shortest connections"
    # This implies we iterate through the sorted edges and attempt to connect them.
    # The prompt says: "Because these two junction boxes were already in the same circuit, nothing happens!"
    # This seemingly implies the "action" of connecting was attempted but resulted in no change.
    # Does this count as one of the "ten shortest connections" made? 
    # "After making the ten shortest connections" -> This phrasing is slightly ambiguous.
    # Does "making a connection" mean successfully bridging two disjoint sets, or does it mean "processing the next shortest edge"?
    # The example says: "The next two junction boxes are 431,825,988 and 425,690,689. Because these two junction boxes were already in the same circuit, nothing happens!"
    # Then it says "This process continues for a while... After making the ten shortest connections..."
    # The ambiguity is whether the "nothing happens" step counts towards the "ten".
    # Let's re-read carefully: "After making the ten shortest connections"
    # If "nothing happens", did we "make a connection"? Probably not.
    # However, if we just skipped it, we wouldn't satisfy the "process continues" description fully if we ignored the count.
    # BUT, the phrase "making a connection" usually implies a successful link.
    # HOWEVER, looking at the logic:
    # 1. (162, 425) -> Success (1)
    # 2. (162, 431) -> Success (2)
    # 3. (906, 805) -> Success (3)
    # 4. (431, 425) -> Fail (Already connected)
    
    # If "ten shortest connections" means 10 *successful* unions, we count only successes.
    # If it means processing the top 10 edges, we count all.
    # Let's look at the result: 11 circuits.
    # Starts with 20 circuits (one per box).
    # Each successful union reduces circuit count by 1.
    # If we end up with 11 circuits, we must have had 20 - 11 = 9 successful unions.
    # So if we made 10 "attempts" (processed 10 edges) and ended up with 9 unions, that fits perfectly!
    # Validating the "Fail" case: the 4th edge was redundant.
    # If we process exactly the first 10 edges, we likely get 9 unions.
    # So the instruction "After making the ten shortest connections" likely refers to "Going down the list of sorted edges and performing the connect action 10 times (regardless of whether it's redundant)".
    
    # Connect until we have a single circuit (MST)
    total_distance = 0
    connections_made = 0
    mst_edges = []
    
    for dist, i, j in edges:
        # We need n-1 connections to connect n nodes fully
        if connections_made >= n - 1:
            break
        
        if union(i, j):
            total_distance += dist
            connections_made += 1
            mst_edges.append((i, j))

    print(f"Total distance to connect all boxes: {total_distance}")

    # Output last 2 connections X coordinates
    if len(mst_edges) >= 2:
        last_1 = mst_edges[-1]
        last_2 = mst_edges[-2]
        
        b1_1, b1_2 = boxes[last_1[0]], boxes[last_1[1]]
        b2_1, b2_2 = boxes[last_2[0]], boxes[last_2[1]]
        
        print("\nLast Connection:")
        print(f"  Box {last_1[0]}: {b1_1} (X={b1_1[0]})")
        print(f"  Box {last_1[1]}: {b1_2} (X={b1_2[0]})")
        
        print("\nSecond to Last Connection:")
        print(f"  Box {last_2[0]}: {b2_1} (X={b2_1[0]})")
        print(f"  Box {last_2[1]}: {b2_2} (X={b2_2[0]})")
    else:
        print("Not enough connections made to show the last 2.")

    # Verify single circuit
    root = find(0)
    for i in range(1, n):
        if find(i) != root:
            print("Warning: Graph is not fully connected!")
            return

    # print(f"Circuit sizes: {sorted_sizes}") # No longer needed based on current goal


if __name__ == "__main__":
    solve()
