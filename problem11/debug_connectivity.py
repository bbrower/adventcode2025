import sys
from main import parse_input, get_path_count

def main():
    file_path = 'input.txt'
    graph = parse_input(file_path)
    
    nodes = ['you', 'dac', 'fft', 'out']
    
    print(f"Checking connectivity for nodes: {nodes}")
    
    # Check all pairs
    for start in nodes:
        for end in nodes:
            if start == end:
                continue
            
            # Skip checking 'out' as start or 'you' as end if we assume standard flow, 
            # but let's check everything just in case.
            
            count = get_path_count(graph, start, end)
            print(f"{start} -> {end}: {count}")

if __name__ == "__main__":
    main()
