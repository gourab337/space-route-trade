"""
Pathfinding and route management for Star Wars Trade Route Game
"""
import random
from collections import deque

class RouteManager:
    """Manages hyperspace lanes and pathfinding between cities"""
    
    def __init__(self, num_cities=5):
        self.num_cities = num_cities
        self.toll_costs = {}
        self.generate_routes()
    
    def generate_routes(self):
        """Generate initial hyperspace lane connections"""
        # Base connections to ensure connectivity
        base_connections = [(0, 1), (1, 2), (2, 3), (3, 4)]
        
        for i, j in base_connections:
            self.toll_costs[(min(i, j), max(i, j))] = random.randint(15, 30)
        
        # Add random extra connections
        extra_count = random.randint(2, 4)
        possible_extras = [
            (i, j) for i in range(self.num_cities) 
            for j in range(i + 1, self.num_cities) 
            if (i, j) not in base_connections
        ]
        random.shuffle(possible_extras)
        
        for i, j in possible_extras[:extra_count]:
            self.toll_costs[(i, j)] = random.randint(15, 30)
    
    def get_direct_toll(self, from_city, to_city):
        """Get toll cost for direct route, or None if no direct route exists"""
        key = tuple(sorted([from_city, to_city]))
        return self.toll_costs.get(key, None)
    
    def get_path_cost(self, start, end):
        """Find shortest path and total cost using BFS"""
        if start == end:
            return 0, [start]
        
        queue = deque([(start, [start], 0)])
        visited = set()
        
        while queue:
            current, path, cost_so_far = queue.popleft()
            if current in visited:
                continue
            visited.add(current)
            
            if current == end:
                return cost_so_far, path
            
            # Check all possible neighbors
            for neighbor in range(self.num_cities):
                if neighbor != current:
                    toll = self.get_direct_toll(current, neighbor)
                    if toll is not None:
                        new_cost = cost_so_far + toll
                        queue.append((neighbor, path + [neighbor], new_cost))
        
        return None, []
    
    def fluctuate_tolls(self, min_toll=10):
        """Randomly adjust toll costs"""
        for key in list(self.toll_costs.keys()):
            change = random.randint(-3, 3)
            self.toll_costs[key] = max(min_toll, self.toll_costs[key] + change)
    
    def regenerate_routes(self):
        """Shift hyperspace lanes - keep some, remove some, add new ones"""
        new_connections = {}
        
        # Keep 70% of existing routes
        keep_count = max(4, int(len(self.toll_costs) * 0.7))
        existing_keys = list(self.toll_costs.keys())
        random.shuffle(existing_keys)
        
        for i in range(min(keep_count, len(existing_keys))):
            key = existing_keys[i]
            new_connections[key] = self.toll_costs[key]
        
        # Add new random routes
        possible_new = [
            (i, j) for i in range(self.num_cities) 
            for j in range(i + 1, self.num_cities) 
            if (i, j) not in new_connections
        ]
        random.shuffle(possible_new)
        add_count = random.randint(2, 4)
        
        for i in range(min(add_count, len(possible_new))):
            key = possible_new[i]
            new_connections[key] = random.randint(15, 30)
        
        self.toll_costs = new_connections
    
    def get_all_routes(self):
        """Get list of all route connections"""
        return list(self.toll_costs.keys())