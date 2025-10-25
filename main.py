"""
Main game loop for Star Wars Trade Route Game
"""
import pygame
import sys

import constants
from audio import AudioManager
from game_state import GameState
from ui_manager import UIManager


class Game:
    """Main game controller"""
    
    def __init__(self):
        # Initialize pygame (includes font, mixer, etc.)
        pygame.init()
        
        # Initialize fonts and constants
        constants.init_constants()
        
        # Initialize mixer
        pygame.mixer.init()
        
        # Create screen
        self.screen = pygame.display.set_mode((constants.WIDTH, constants.HEIGHT))
        pygame.display.set_caption("Star Wars Trade Route Game")
        
        # Initialize managers
        self.audio = AudioManager()
        self.game_state = GameState()
        self.ui = UIManager(self.screen, constants.WIDTH, constants.HEIGHT)
        
        # Start intro music
        self.audio.play_intro(loop=True)
        
        # Set initial cursor
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
    
    def handle_events(self):
        """Handle all user input"""
        mouse_pos = pygame.mouse.get_pos()
        
        # Update cursor based on hover state
        self.ui.update_cursor(mouse_pos, self.game_state.state, self.game_state.cities)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self._handle_click(mouse_pos)
    
    def _handle_click(self, pos):
        """Handle mouse clicks"""
        state = self.game_state.state
        
        # Check UI buttons
        button_clicked = self.ui.check_button_click(pos, state)
        
        if button_clicked:
            self.audio.play_click()
            self._handle_button_action(button_clicked)
            return
        
        # Check city clicks in playing state
        if state == "playing":
            for i, city in enumerate(self.game_state.cities):
                if city.is_clicked(pos):
                    self.audio.play_click()
                    self.game_state.selected_city = i
                    break
    
    def _handle_button_action(self, action):
        """Execute button action"""
        gs = self.game_state
        
        # Menu actions
        if action == "start":
            gs.state = "playing"
            gs.game_time = constants.GAME_DURATION
            self.audio.stop_intro()
            self.audio.play_background(loop=True)
        
        elif action == "leaderboard":
            gs.state = "leaderboard"
        
        elif action == "back":
            gs.state = "intro"
            self.audio.stop_background()
            self.audio.play_intro(loop=True)
        
        elif action == "reset":
            self.audio.stop_all()
            self.game_state.reset()
            self.audio.play_intro(loop=True)
        
        elif action == "exit":
            gs.end_game()
            self.audio.stop_all()
            gs.state = "intro"
            self.audio.play_intro(loop=True)
            gs.selected_city = None
        
        # Trading actions
        elif action == "buy":
            success, msg = gs.buy(1)
            gs.show_message(msg)
        
        elif action == "buy_50":
            success, msg = gs.buy_percentage(0.5)
            gs.show_message(msg)
        
        elif action == "buy_max":
            success, msg = gs.buy_max()
            gs.show_message(msg)
        
        elif action == "sell":
            success, msg = gs.sell(1)
            gs.show_message(msg)
        
        elif action == "sell_50":
            success, msg = gs.sell_percentage(0.5)
            gs.show_message(msg)
        
        elif action == "sell_all":
            success, msg = gs.sell_all()
            gs.show_message(msg)
        
        elif action == "travel":
            success, msg = gs.travel()
            gs.show_message(msg)
    
    def update(self):
        """Update game state"""
        if self.game_state.state == "playing":
            self.game_state.update_timer()
            self.game_state.check_game_over()
        
        self.game_state.update_message()
    
    def draw(self):
        """Render everything"""
        state = self.game_state.state
        mouse_pos = pygame.mouse.get_pos()
        
        if state == "intro":
            self.ui.draw_intro_screen()
        
        elif state == "leaderboard":
            self.ui.draw_leaderboard_screen(self.game_state.leaderboard)
        
        elif state == "playing":
            self.ui.draw_playing_screen(self.game_state, mouse_pos)
        
        elif state == "end":
            # Draw playing screen in background
            self.ui.draw_playing_screen(self.game_state, mouse_pos)
            # Draw game over overlay
            time_up = self.game_state.game_time <= 0
            self.ui.draw_end_screen(self.game_state.score, time_up)
        
        pygame.display.flip()
    
    def run(self):
        """Main game loop"""
        clock = pygame.time.Clock()
        
        while True:
            self.handle_events()
            self.update()
            self.draw()
            clock.tick(constants.FPS)


def main():
    """Entry point"""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()