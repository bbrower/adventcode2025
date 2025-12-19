import sys
from main import parse_input

def find_all_paths(graph, current, end, path):
    path = path + [current]
    if current == end:
        return [path]
    if current not in graph:
        return []
    
    paths = []
    for neighbor in graph[current]:
        new_paths = find_all_paths(graph, neighbor, end, path)
        paths.extend(new_paths)
    return paths

def main():
    file_path = 'input.txt'
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        
    graph = parse_input(file_path)
    
    start_node = 'you'
    end_node = 'out'
    
    all_paths = find_all_paths(graph, start_node, end_node, [])
    
    output_file = 'solutions.txt'
    with open(output_file, 'w') as f:
        for p in all_paths:
            f.write(" -> ".join(p) + "\n")
            
    print(f"Found {len(all_paths)} paths. Saved to {output_file}")

if __name__ == "__main__":
    main()
