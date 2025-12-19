import os
import time
import sys
from visualizer import DialVisualizer

visualize = False

visualize = False


def process_instructions(lines, start_position=50, visualize=False):
    position = start_position
    total_crossings = 0
    cross_and_land_at_zero = 0
    landing_on_zero = 0

    viz = None
    if visualize:
        viz = DialVisualizer()
        viz.start()

    try:
        for line in lines:
            line = line.strip()
            last_position = position
            if not line:
                continue
            crossings = 0
                
            direction = line[0]
            try:
                amount = int(line[1:])
            except ValueError:
                # print(f"Skipping invalid line: {line}")
                continue

            if direction == 'R':
                crossings = (position + amount - 1) // 100
                position = (position + amount) % 100
            elif direction == 'L':
                crossings = abs((position - amount) // 100)
                if position == 0:
                    crossings -= 1
                    if crossings < 0: crossings = 0
                position = (position - amount) % 100
            else:
                pass # Unknown direction

            if(crossings > 0 and position == 0):
                cross_and_land_at_zero += 1

            if position == 0:
                landing_on_zero += 1
                crossings += 1
                
            total_crossings += crossings
            
            if visualize:
                viz.update(position, total_crossings, landing_on_zero, cross_and_land_at_zero, line)
                time.sleep(0.005) # Adjust speed here
                
    finally:
        if visualize and viz:
            viz.stop()
        
    return position, total_crossings, landing_on_zero, cross_and_land_at_zero

def solve():
    input_path = 'advent-2025/problem1/input.txt'
    
    if not os.path.exists(input_path):
        print(f"Error: {input_path} not found.")
        return

    with open(input_path, 'r') as f:
        lines = f.readlines()

    # Pass visualize=True to enable the animation
    # Pass visualize=True to enable the animation
    position, total_crossings, landing_on_zero, cross_and_land_at_zero = process_instructions(lines, visualize=visualize)

    print(f"Final Position: {position}")
    print(f"Total Zero Crossings: {total_crossings}")
    # print(f"Crossed zero and landed at zero: {cross_and_land_at_zero}")
    # print(f"Landed on zero: {landing_on_zero}")

if __name__ == "__main__":
    solve()
