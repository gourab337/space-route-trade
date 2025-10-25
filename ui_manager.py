"""
UI management for Star Wars Trade Route Game
"""
import pygame
import constants
from button import Button
from renderer import Renderer

class UIManager:
    """Manages all UI elements and screens"""
    
    def __init__(self, screen, width, height):
        self.screen = screen
        self.width = width
        self.height = height
        self.renderer = Renderer(self.screen, self.width, self.height)
        self._create_buttons()
    
    def _create_buttons(self):
        """Create all game buttons"""
        # Game action buttons (8 buttons)
        button_width = 105
        button_height = 45
        button_y = 600
        num_buttons = 8
        start_x = (self.width - (num_buttons * button_width + (num_buttons - 1) * 10)) // 2
        
        self.game_buttons = []
        button_configs = [
            ("Buy", 0, constants.GREEN),
            ("Buy 50%", 1, constants.GREEN),
            ("Buy-Max", 2, constants.GREEN),
            ("Sell", 3, constants.RED),
            ("Sell 50%", 4, constants.RED),
            ("Sell-All", 5, constants.RED),
            ("Travel", 6, constants.BLUE),
            ("Exit", 7, constants.GRAY),
        ]
        
        for text, offset, color in button_configs:
            x = start_x + offset * 115
            self.game_buttons.append(
                Button(text, x, button_y, button_width, button_height, color, None)
            )
        
        # Menu buttons
        self.intro_button = Button("Start Game", self.width // 2 - 100, self.height - 150, 200, 50, constants.GREEN, None)
        self.leaderboard_button = Button("Leaderboard", self.width // 2 - 100, self.height - 80, 200, 50, constants.BLUE, None)
        self.reset_button = Button("Play Again", self.width // 2 - 100, self.height // 2 + 100, 200, 50, constants.GREEN, None)
        self.back_button = Button("Back", self.width // 2 - 100, self.height - 100, 200, 50, constants.GREEN, None)
    
    def update_cursor(self, mouse_pos, game_state, cities):
        """Update cursor based on what's being hovered"""
        show_hand = False
        
        if game_state == "intro":
            show_hand = (self.intro_button.update_hover(mouse_pos) or 
                        self.leaderboard_button.update_hover(mouse_pos))
        elif game_state == "leaderboard":
            show_hand = self.back_button.update_hover(mouse_pos)
        elif game_state == "end":
            show_hand = (self.reset_button.update_hover(mouse_pos) or 
                        self.leaderboard_button.update_hover(mouse_pos))
        else:
            for button in self.game_buttons:
                if button.update_hover(mouse_pos):
                    show_hand = True
                    break
        
        if game_state == "playing":
            for city in cities:
                if city.is_hovered(mouse_pos):
                    show_hand = True
                    break
        
        if show_hand:
            pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
        else:
            pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
    
    def draw_intro_screen(self):
        """Draw intro/menu screen"""
        self.renderer.draw_background()
        self.renderer.draw_title("Star Wars Trade Route Game", 50)
        
        crawl_text = [
            "A long time ago, in a galaxy far, far away....",
            "",
            "EMPIRE STRIKES BACK: HYPERSPACE HEIST",
            "Imperial Blockade Runners have 60 SECONDS",
            "to plunder the Outer Rim before TIE Fighters",
            "arrive for the biggest Imperial Patrol ever!",
            "",
            "* 60-SECOND TRADE CHALLENGE:",
            "• Buy low, sell high, travel FAST!",
            "• Dynamic hyperspace lanes SHIFT every jump!",
            "• Timer = YOUR LIFE. Beat the TIE Fighters!",
            "• Max score when patrol arrives!",
            "",
            "The clock is ticking... May the Force be with you!",
            "* HYPERSPACE HEIST BEGINS *"
        ]
        
        y = 100
        for i, line in enumerate(crawl_text):
            color = constants.GOLD if i in [0, 3, 7, 12] else constants.WHITE
            self.renderer.draw_centered_text(line, y, constants.SMALL_FONT, color)
            y += 22
        
        self.intro_button.draw(self.screen)
        self.leaderboard_button.draw(self.screen)
    
    def draw_leaderboard_screen(self, leaderboard):
        """Draw leaderboard screen"""
        self.renderer.draw_background()
        self.renderer.draw_title("Leaderboard", 50)
        
        scores = leaderboard.get_top_scores()
        
        if not scores:
            self.renderer.draw_centered_text("No scores yet!", 150, constants.SMALL_FONT, constants.WHITE)
        else:
            for i, s in enumerate(scores):
                rank_color = constants.GOLD if i == 0 else constants.WHITE
                text = f"{i+1}. {s}"
                self.renderer.draw_centered_text(text, 100 + i * 40, constants.TEXT_FONT, rank_color)
        
        self.back_button.draw(self.screen)
    
    def draw_playing_screen(self, game_state_obj, mouse_pos):
        """Draw main playing screen"""
        self.renderer.draw_background()
        
        # Title
        self.renderer.draw_title("Star Wars Trade Route Game", 20)
        
        # Stats
        info_text = f"Money: {game_state_obj.money} ETH | Cargo: {game_state_obj.cargo} | Score: {game_state_obj.score}"
        self.renderer.draw_text(info_text, 20, 80, constants.TEXT_FONT)
        
        # Timer
        self.renderer.draw_timer(game_state_obj.game_time)
        
        # Current city
        current_city_name = game_state_obj.cities[game_state_obj.current_city].name
        self.renderer.draw_text(f"Current: {current_city_name}", 20, 110, constants.SMALL_FONT, constants.GOLD)
        
        # Message
        if game_state_obj.message_time > 0:
            self.renderer.draw_text(game_state_obj.message, 20, 135, constants.TEXT_FONT, constants.GOLD)
        
        # Route info
        if game_state_obj.selected_city is not None and game_state_obj.selected_city != game_state_obj.current_city:
            direct_toll = game_state_obj.route_manager.get_direct_toll(
                game_state_obj.current_city, game_state_obj.selected_city
            )
            
            if direct_toll is not None:
                dest_name = game_state_obj.cities[game_state_obj.selected_city].name
                dest_info = f"DIRECT to {dest_name}: {direct_toll} ETH"
                color = constants.GREEN
            else:
                cost, path = game_state_obj.route_manager.get_path_cost(
                    game_state_obj.current_city, game_state_obj.selected_city
                )
                dest_name = game_state_obj.cities[game_state_obj.selected_city].name
                if cost is not None:
                    dest_info = f"MULTI to {dest_name}: {cost} ETH"
                    color = constants.YELLOW
                else:
                    dest_info = "NO ROUTE!"
                    color = constants.RED
            
            self.renderer.draw_text(dest_info, 20, 165, constants.SMALL_FONT, color)
        
        # Draw routes
        routes = game_state_obj.route_manager.get_all_routes()
        self.renderer.draw_routes(routes, game_state_obj.cities, game_state_obj.route_manager.toll_costs)
        
        # Draw cities
        planet_hovered = None
        for i, city in enumerate(game_state_obj.cities):
            if city.is_hovered(mouse_pos):
                planet_hovered = i
                break
        
        for i, city in enumerate(game_state_obj.cities):
            is_selected = (i == game_state_obj.current_city or i == game_state_obj.selected_city)
            is_hovered = (planet_hovered == i)
            city.draw(self.screen, is_selected, is_hovered)
        
        # Draw buttons
        for button in self.game_buttons:
            button.draw(self.screen)
    
    def draw_end_screen(self, score, time_up=False):
        """Draw game over screen"""
        self.renderer.draw_game_over_screen(score, time_up)
        self.reset_button.draw(self.screen)
        self.leaderboard_button.draw(self.screen)
    
    def check_button_click(self, pos, state):
        """Check which button was clicked and return button index or name"""
        if state == "intro":
            if self.intro_button.is_clicked(pos):
                return "start"
            elif self.leaderboard_button.is_clicked(pos):
                return "leaderboard"
        
        elif state == "leaderboard":
            if self.back_button.is_clicked(pos):
                return "back"
        
        elif state == "end":
            if self.reset_button.is_clicked(pos):
                return "reset"
            elif self.leaderboard_button.is_clicked(pos):
                return "leaderboard"
        
        elif state == "playing":
            button_names = ["buy", "buy_50", "buy_max", "sell", "sell_50", "sell_all", "travel", "exit"]
            for i, button in enumerate(self.game_buttons):
                if button.is_clicked(pos):
                    return button_names[i]
        
        return None