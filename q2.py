
def is_valid(region, color, graph, current_assignment):
    """Checks if assigning a color violates the rule that neighbors cannot share colors."""
    for neighbor in graph.get(region, []):
        if current_assignment.get(neighbor) == color:
            return False 
    return True

def solve_map_coloring(regions, graph, colors, current_assignment=None):
    """Uses Backtracking with a Degree Heuristic to solve the map."""
    if current_assignment is None:
        current_assignment = {}
        
    if len(current_assignment) == len(regions):
        return current_assignment
        
    uncolored_regions = [r for r in regions if r not in current_assignment]
    
    uncolored_regions.sort(key=lambda r: len(graph.get(r, [])), reverse=True)
    current_region = uncolored_regions[0]

    for color in colors:
        if is_valid(current_region, color, graph, current_assignment):
            current_assignment[current_region] = color
            
            result = solve_map_coloring(regions, graph, colors, current_assignment)
            if result:
                return result 
                
            # Backtrack
            del current_assignment[current_region]
            
    return None 

available_colors = ['Red', 'Green', 'Blue', 'Yellow'] 

telangana_graph = {
    'Adilabad': ['Kumurambheem Asifabad', 'Nirmal'],
    'Kumurambheem Asifabad': ['Adilabad', 'Nirmal', 'Mancherial'],
    'Nirmal': ['Adilabad', 'Kumurambheem Asifabad', 'Mancherial', 'Jagtial', 'Nizamabad'],
    'Nizamabad': ['Nirmal', 'Jagtial', 'Kamareddy'],
    'Jagtial': ['Nizamabad', 'Nirmal', 'Mancherial', 'Peddapalli', 'Karimnagar', 'Rajanna Sircilla'],
    'Mancherial': ['Kumurambheem Asifabad', 'Nirmal', 'Jagtial', 'Peddapalli', 'Jayashankar Bhupalpally'],
    'Peddapalli': ['Jagtial', 'Mancherial', 'Jayashankar Bhupalpally', 'Karimnagar'],
    'Kamareddy': ['Nizamabad', 'Rajanna Sircilla', 'Siddipet', 'Medak', 'Sangareddy'],
    'Rajanna Sircilla': ['Kamareddy', 'Jagtial', 'Karimnagar', 'Siddipet'],
    'Karimnagar': ['Rajanna Sircilla', 'Jagtial', 'Peddapalli', 'Jayashankar Bhupalpally', 'Warangal Urban', 'Siddipet'],
    'Jayashankar Bhupalpally': ['Mancherial', 'Peddapalli', 'Karimnagar', 'Warangal Urban', 'Warangal Rural', 'Mulugu'],
    'Sangareddy': ['Kamareddy', 'Medak', 'Medchal Malkajgiri', 'Hyderabad', 'Rangareddy', 'Vikarabad'],
    'Medak': ['Kamareddy', 'Siddipet', 'Medchal Malkajgiri', 'Sangareddy'],
    'Siddipet': ['Kamareddy', 'Rajanna Sircilla', 'Karimnagar', 'Jangaon', 'Yadadri Bhuvanagiri', 'Medchal Malkajgiri', 'Medak'],
    'Jangaon': ['Siddipet', 'Warangal Urban', 'Warangal Rural', 'Mahabubabad', 'Suryapet', 'Yadadri Bhuvanagiri'],
    'Warangal Urban': ['Karimnagar', 'Jayashankar Bhupalpally', 'Warangal Rural', 'Jangaon'],
    'Warangal Rural': ['Jayashankar Bhupalpally', 'Mulugu', 'Mahabubabad', 'Jangaon', 'Warangal Urban'],
    'Mulugu': ['Jayashankar Bhupalpally', 'Warangal Rural', 'Mahabubabad', 'Bhadradri Kothagudem'],
    'Bhadradri Kothagudem': ['Mulugu', 'Mahabubabad', 'Khammam'],
    'Vikarabad': ['Sangareddy', 'Rangareddy', 'Mahabubnagar', 'Narayanpet'],
    'Hyderabad': ['Medchal Malkajgiri', 'Rangareddy', 'Sangareddy'],
    'Medchal Malkajgiri': ['Medak', 'Siddipet', 'Yadadri Bhuvanagiri', 'Rangareddy', 'Hyderabad', 'Sangareddy'],
    'Rangareddy': ['Vikarabad', 'Sangareddy', 'Hyderabad', 'Medchal Malkajgiri', 'Yadadri Bhuvanagiri', 'Nalgonda', 'Mahabubnagar', 'Nagarkurnool'],
    'Yadadri Bhuvanagiri': ['Siddipet', 'Jangaon', 'Suryapet', 'Nalgonda', 'Rangareddy', 'Medchal Malkajgiri'],
    'Nalgonda': ['Rangareddy', 'Yadadri Bhuvanagiri', 'Suryapet', 'Nagarkurnool'],
    'Suryapet': ['Yadadri Bhuvanagiri', 'Jangaon', 'Mahabubabad', 'Khammam', 'Nalgonda'],
    'Mahabubabad': ['Jangaon', 'Warangal Rural', 'Mulugu', 'Bhadradri Kothagudem', 'Khammam', 'Suryapet'],
    'Khammam': ['Suryapet', 'Mahabubabad', 'Bhadradri Kothagudem'],
    'Narayanpet': ['Vikarabad', 'Mahabubnagar', 'Wanaparthy', 'Jogulamba Gadwal'],
    'Mahabubnagar': ['Vikarabad', 'Rangareddy', 'Nagarkurnool', 'Wanaparthy', 'Narayanpet'],
    'Nagarkurnool': ['Mahabubnagar', 'Rangareddy', 'Nalgonda', 'Wanaparthy'],
    'Wanaparthy': ['Narayanpet', 'Mahabubnagar', 'Nagarkurnool', 'Jogulamba Gadwal'],
    'Jogulamba Gadwal': ['Narayanpet', 'Wanaparthy']
}

telangana_regions = list(telangana_graph.keys())

print(f"Solving Map Coloring for {len(telangana_regions)} Districts of Telangana...\n")
solution = solve_map_coloring(telangana_regions, telangana_graph, available_colors)

if solution:
    print("Solution Found! Here is your coloring assignment:")
    print("-" * 40)
    for region, color in sorted(solution.items()):
        print(f"{region.ljust(25)} : {color}")
else:
    print("No solution could be found with the given colors.")