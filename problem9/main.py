import sys

def solve():
    if len(sys.argv) < 2:
        print("Usage: python main.py <input_file>")
        return

    filename = sys.argv[1]
    points = []

    try:
        with open(filename, 'r') as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) >= 2:
                    try:
                        x = int(parts[0])
                        y = int(parts[1])
                        points.append((x, y))
                    except ValueError:
                        continue
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return

    if not points:
        print("No points found.")
        return

    # Validate path segments (Green tiles logic)
    # The list is a closed loop of Red tiles connected by Green tiles
    # Adjacent tiles in list must share x or y coordinate
    perimeter_length = 0
    num_points = len(points)
    
    print(f"Parsed {num_points} Red tiles.")
    
    for i in range(num_points):
        p1 = points[i]
        p2 = points[(i + 1) % num_points] # Wrap around
        
        if p1[0] != p2[0] and p1[1] != p2[1]:
            print(f"Warning: Segment between {p1} and {p2} is not axis-aligned (diagonal).")
        
        dist = abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])
        perimeter_length += dist

    print(f"Total loop perimeter (Red + Green path): {perimeter_length}")
    
    # Valid rectangles logic:
    # 1. Defined by ANY two Red tiles (p1, p2).
    # 2. Must be completely inside the polygon (Inclusive).
    #    - Center of rectangle must be inside/on boundary.
    #    - No polygon edge may pass through the STRICT interior of the rectangle.

    segments = []
    for i in range(num_points):
        p1 = points[i]
        p2 = points[(i + 1) % num_points]
        segments.append((p1, p2))

    def is_point_inside(px, py, poly_segments):
        # Ray casting algorithm
        # Cast ray to the right (positive x)
        inside = False
        for sp1, sp2 in poly_segments:
            sx1, sy1 = sp1
            sx2, sy2 = sp2
            
            # Check if segment overlaps y range of point
            # Use strict comparison for one and inclusive for other to handle vertices
            # and avoid double counting.
            # Logic: (sy1 > py) != (sy2 > py) checks if py is between sy1 and sy2
            if (sy1 > py) != (sy2 > py):
                # Calculate x intersection
                # x = sx1 + (py - sy1) * (sx2 - sx1) / (sy2 - sy1)
                # We want intersect_x > px
                
                # Floating point safe division
                # For rectilinear, edges are either vertical (sx1==sx2) or horizontal (sy1==sy2).
                
                if sy1 == sy2: 
                    # Horizontal segment. 
                    # The condition (sy1 > py) != (sy2 > py) will never be true because sy1==sy2.
                    # So horizontal segments are ignored effectively (ray parallel/colinear).
                    # This is correct for standard ray casting if we handle 'on boundary' separately or implicitly?
                    # Since we use Center, likely not colinear unless height=0 (not possible if loops valid).
                    continue
                
                # Vertical segment
                # sx1 == sx2
                intersect_x = sx1
                if px < intersect_x:
                    inside = not inside
        return inside

    def is_strictly_inside(rect_x_min, rect_x_max, rect_y_min, rect_y_max, seg_p1, seg_p2):
        # Check if a segment intersects the STRICT interior of the rect.
        
        # Check by axis alignment
        if seg_p1[0] == seg_p2[0]: # Vertical Segment
            x = seg_p1[0]
            # Must be strictly within x bounds
            if rect_x_min < x < rect_x_max:
                # Must overlap strictly within y bounds
                seg_y_min = min(seg_p1[1], seg_p2[1])
                seg_y_max = max(seg_p1[1], seg_p2[1])
                overlap_min = max(seg_y_min, rect_y_min)
                overlap_max = min(seg_y_max, rect_y_max)
                if overlap_min < overlap_max:
                    return True
        else: # Horizontal Segment
            y = seg_p1[1]
            # Must be strictly within y bounds
            if rect_y_min < y < rect_y_max:
                # Must overlap strictly within x bounds
                seg_x_min = min(seg_p1[0], seg_p2[0])
                seg_x_max = max(seg_p1[0], seg_p2[0])
                overlap_min = max(seg_x_min, rect_x_min)
                overlap_max = min(seg_x_max, rect_x_max)
                if overlap_min < overlap_max:
                    return True
        return False

    max_area = 0
    
    # Iterate through all unique pairs of Red tiles
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            p1 = points[i]
            p2 = points[j]
            
            x1, y1 = p1
            x2, y2 = p2
            
            width = abs(x1 - x2) + 1
            height = abs(y1 - y2) + 1
            area = width * height
            
            if area <= max_area:
                continue
                
            rx_min, rx_max = min(x1, x2), max(x1, x2)
            ry_min, ry_max = min(y1, y2), max(y1, y2)
            
            # 1. Check if Center is Inside
            center_x = (rx_min + rx_max) / 2.0
            center_y = (ry_min + ry_max) / 2.0
            
            if not is_point_inside(center_x, center_y, segments):
                continue
            
            # 2. Check strict intersection with boundaries
            valid = True
            for seg in segments:
                if is_strictly_inside(rx_min, rx_max, ry_min, ry_max, seg[0], seg[1]):
                    valid = False
                    break
            
            if valid:
                max_area = area

    print(f"Max Area: {max_area}")

if __name__ == "__main__":
    solve()
