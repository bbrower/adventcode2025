import argparse
from itertools import permutations

def parse_input(file_path):
    graph = {}
    with open(file_path, 'r') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split(':')
            node = parts[0].strip()
            neighbors = parts[1].strip().split()
            graph[node] = neighbors
    return graph

def count_paths(graph, current, end, memo):
    if current == end:
        return 1
    if current in memo:
        return memo[current]
    
    total_paths = 0
    if current in graph:
        for neighbor in graph[current]:
            # Use a tuple of (current, end) for memoization key since end varies now
            pass 
            # Actually, standard recursion with memoizing just 'current' is risky if 'end' changes across calls 
            # BUT: for a specific (start, end) count, 'end' is fixed. 
            # We should clear memo or include end in key if we reuse memo across distinct (u, v) queries.
            # Let's clean up this signature in the recursive call below.
            
    # Re-implementing correctly below
    return 0

# Helper to actually perform the recursion with a specific end target
def count_paths_recursive(graph, current, end, memo):
    if current == end:
        return 1
    if current in memo:
        return memo[current]
    
    total_paths = 0
    if current in graph:
        for neighbor in graph[current]:
            total_paths += count_paths_recursive(graph, neighbor, end, memo)
    
    memo[current] = total_paths
    return total_paths

# Wrapper to handle fresh memoization for each query
def get_path_count(graph, start, end):
    return count_paths_recursive(graph, start, end, {})

def main():
    parser = argparse.ArgumentParser(description='Count paths in a DAG.')
    parser.add_argument('file_path', nargs='?', default='test_input.txt', help='Input file path')
    parser.add_argument('--required', nargs='+', default=[], help='List of required nodes to visit')
    parser.add_argument('--start', default='you', help='Start node')
    parser.add_argument('--end', default='out', help='End node')
    parser.add_argument('--save-paths', action='store_true', help='Save all paths to solutions.txt (slow for many paths)')
    args = parser.parse_args()

    graph = parse_input(args.file_path)
    
    start_node = args.start
    end_node = args.end
    
    # Handle comma-separated inputs in required nodes
    required = []
    if args.required:
        for r in args.required:
            required.extend(r.split(','))
    
    # Check if start/end nodes exist
    if start_node not in graph and start_node != end_node and any(start_node in val for val in graph.values()) is False:
        pass
    
    total_valid_paths = 0
    saved_paths = []
    
    if not required:
        total_valid_paths = get_path_count(graph, start_node, end_node)
        if args.save_paths:
            saved_paths = find_all_paths(graph, start_node, end_node)
    else:
        for perm in permutations(required):
            sequence = [start_node] + list(perm) + [end_node]
            path_count = 1
            possible = True
            
            # 1. Fast counting
            for i in range(len(sequence) - 1):
                u, v = sequence[i], sequence[i+1]
                count = get_path_count(graph, u, v)
                if count == 0:
                    possible = False
                    break
                path_count *= count
            
            if possible:
                total_valid_paths += path_count
                
                # 2. Slow enumeration (only if requested)
                if args.save_paths:
                    segment_paths_list = []
                    # We need to re-fetch actual paths
                    for i in range(len(sequence) - 1):
                        u, v = sequence[i], sequence[i+1]
                        paths = find_all_paths(graph, u, v)
                        segment_paths_list.append(paths)
                        
                    import itertools
                    for combination in itertools.product(*segment_paths_list):
                        full_path = combination[0]
                        for next_seg in combination[1:]:
                            full_path = full_path + next_seg[1:]
                        saved_paths.append(full_path)

    print(f"Total paths from '{start_node}' to '{end_node}' visiting {required}: {total_valid_paths}")
    
    if args.save_paths and saved_paths:
        with open('solutions.txt', 'w') as f:
            for p in saved_paths:
                f.write(" -> ".join(p) + "\n")
        print(f"Paths saved to solutions.txt")

def find_all_paths(graph, start, end, path=[]):
    path = path + [start]
    if start == end:
        return [path]
    if start not in graph:
        return []
    paths = []
    for node in graph[start]:
        newpaths = find_all_paths(graph, node, end, path)
        for newpath in newpaths:
            paths.append(newpath)
    return paths

if __name__ == "__main__":
    main()
