"""
Game state management for Star Wars Trade Route Game
"""
import random
from typing import Optional
from constants import INITIAL_MONEY, GAME_DURATION
from city import City
from pathfinding import RouteManager
from leaderboard import Leaderboard

class GameState:
    """Manages core game state and logic"""
    
    def __init__(self):
        self.state = "intro"  # intro, playing, leaderboard, end
        self.money = INITIAL_MONEY
        self.cargo = 0
        self.score = 0
        self.score_saved = False
        self.game_time = GAME_DURATION
        
        # Message system
        self.message = ""
        self.message_time = 0
        
        # Cities
        self.cities = [
            City("Hoth", 150, 200),
            City("Tatooine", 200, 500),
            City("Mustafar", 500, 450),
            City("Dagobah", 700, 200),
            City("Jedha", 850, 500),
        ]
        
        self.current_city = 0
        self.selected_city: Optional[int] = None
        
        # Route management
        self.route_manager = RouteManager(len(self.cities))
        
        # Leaderboard
        self.leaderboard = Leaderboard()
    
    def reset(self):
        """Reset game state for new game"""
        self.__init__()
    
    def show_message(self, msg, duration=180):
        """Display temporary message"""
        self.message = msg
        self.message_time = duration
    
    def update_timer(self):
        """Update game timer"""
        if self.state == "playing" and self.game_time > 0:
            self.game_time -= 1
            if self.game_time <= 0:
                self.end_game()
    
    def update_message(self):
        """Update message timer"""
        if self.message_time > 0:
            self.message_time -= 1
    
    def check_game_over(self):
        """Check if game should end"""
        if self.state == "playing":
            if self.money < 5 or self.game_time <= 0:
                self.end_game()
    
    def end_game(self):
        """End the game"""
        self.state = "end"
        if not self.score_saved:
            self.leaderboard.save_score(self.score)
            self.score_saved = True
    
    # Trading actions
    def buy(self, amount=1):
        """Buy cargo from current city"""
        city = self.cities[self.current_city]
        cost = amount * city.price
        
        if self.money >= cost:
            self.money -= cost
            self.cargo += amount
            return True, f"Bought {amount} for {cost} ETH"
        return False, "Not enough money!"
    
    def buy_max(self):
        """Buy maximum possible cargo"""
        city = self.cities[self.current_city]
        if city.price == 0:
            return False, "Invalid price!"
        
        max_buy = self.money // city.price
        if max_buy > 0:
            return self.buy(max_buy)
        return False, "Not enough money!"
    
    def buy_percentage(self, percentage):
        """Buy a percentage of max possible cargo"""
        city = self.cities[self.current_city]
        if city.price == 0:
            return False, "Invalid price!"
        
        max_buy = self.money // city.price
        if max_buy == 0:
            return False, "Not enough money!"
        
        amount = max(1, int(max_buy * percentage))
        return self.buy(amount)
    
    def sell(self, amount=1):
        """Sell cargo at current city"""
        if self.cargo < amount:
            return False, "Not enough cargo!"
        
        city = self.cities[self.current_city]
        total_gain = 0
        
        for _ in range(amount):
            gain = city.price + random.randint(5, 20)
            total_gain += gain
        
        self.money += total_gain
        self.cargo -= amount
        self.score += total_gain
        
        return True, f"Sold {amount} for {total_gain} ETH"
    
    def sell_all(self):
        """Sell all cargo"""
        if self.cargo == 0:
            return False, "No cargo to sell!"
        
        amount = self.cargo
        success, msg = self.sell(amount)
        return success, msg.replace(f"{amount}", f"ALL {amount}")
    
    def sell_percentage(self, percentage):
        """Sell a percentage of cargo"""
        if self.cargo == 0:
            return False, "No cargo to sell!"
        
        amount = max(1, int(self.cargo * percentage))
        return self.sell(amount)
    
    def travel(self):
        """Travel to selected city"""
        if self.selected_city is None or self.selected_city == self.current_city:
            return False, "Select a different planet!"
        
        # Check for direct route
        direct_toll = self.route_manager.get_direct_toll(self.current_city, self.selected_city)
        
        if direct_toll is not None:
            total_toll = direct_toll
            path_type = "DIRECT"
        else:
            # Find multi-hop path
            cost, path = self.route_manager.get_path_cost(self.current_city, self.selected_city)
            if cost is None:
                return False, "No hyperspace route found!"
            total_toll = cost
            path_type = "MULTI"
        
        if self.money >= total_toll:
            self.money -= total_toll
            self.current_city = self.selected_city
            self.selected_city = None
            self._fluctuate_economy()
            
            city_name = self.cities[self.current_city].name
            return True, f"{path_type} to {city_name}! Paid {total_toll} ETH\nHYPERSPACE LANES SHIFTED!"
        
        return False, f"Need {total_toll} ETH to travel!"
    
    def _fluctuate_economy(self):
        """Fluctuate prices and regenerate routes after travel"""
        for city in self.cities:
            city.fluctuate_price()
        
        self.route_manager.fluctuate_tolls()
        self.route_manager.regenerate_routes()