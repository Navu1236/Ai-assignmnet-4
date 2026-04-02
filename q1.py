def is_valid(region, color, graph, current_assignment):
    """
    Checks the core CSP constraint: No two adjacent regions can have the same color.
    """
    for neighbor in graph.get(region, []):
        if current_assignment.get(neighbor) == color:
            return False # Constraint violated
    return True

def solve_map_coloring(regions, graph, colors, current_assignment=None):
    """
    Uses Backtracking to find a valid color assignment for all regions.
    """
    if current_assignment is None:
        current_assignment = {}
        
    if len(current_assignment) == len(regions):
        return current_assignment
        
    uncolored_regions = [r for r in regions if r not in current_assignment]
    current_region = uncolored_regions[0]
    
    # Try assigning each available color to the current region
    for color in colors:
        if is_valid(current_region, color, graph, current_assignment):
            # If the color is valid, assign it
            current_assignment[current_region] = color
            
            # Recursively try to color the rest of the map
            result = solve_map_coloring(regions, graph, colors, current_assignment)
            if result:
                return result # Success!
                
            del current_assignment[current_region]
            
    return None 


australia_regions = ['WA', 'NT', 'SA', 'Queensland', 'NSW', 'V', 'T']

available_colors = ['Red', 'Green', 'Blue'] 

australia_graph = {
    'WA': ['NT', 'SA'],
    'NT': ['WA', 'SA', 'Queensland'],
    'SA': ['WA', 'NT', 'Queensland', 'NSW', 'V'],
    'Queensland': ['NT', 'SA', 'NSW'],
    'NSW': ['Queensland', 'SA', 'V'],
    'V':  ['SA', 'NSW'],
    'T':  []
}

print("Solving Australia Map Coloring...\n")
solution = solve_map_coloring(australia_regions, australia_graph, available_colors)

if solution:
    print("Solution Found:")
    for region, color in solution.items():
        print(f"  {region}: {color}")
else:
    print("No solution could be found with the given colors.")