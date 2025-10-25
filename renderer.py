"""
Rendering utilities for Star Wars Trade Route Game
"""
import pygame
import random
import constants

class Renderer:
    """Handles all game rendering"""
    
    def __init__(self, screen, width, height):
        self.screen = screen
        self.width = width
        self.height = height
        self.background = self._create_starfield()
    
    def _create_starfield(self):
        """Create starfield background"""
        background = pygame.Surface((self.width, self.height))
        background.fill(constants.BLACK)
        for _ in range(500):
            x = random.randint(0, self.width)
            y = random.randint(0, self.height)
            pygame.draw.circle(background, (200, 200, 200), (x, y), 1)
        return background
    
    def draw_background(self):
        """Draw starfield background"""
        self.screen.blit(self.background, (0, 0))
    
    def draw_title(self, text, y=20, color=constants.GOLD):
        """Draw centered title text"""
        title = constants.TITLE_FONT.render(text, True, color)
        self.screen.blit(title, (self.width // 2 - title.get_width() // 2, y))
    
    def draw_text(self, text, x, y, font=constants.TEXT_FONT, color=constants.WHITE):
        """Draw text at position"""
        text_surf = font.render(text, True, color)
        self.screen.blit(text_surf, (x, y))
    
    def draw_centered_text(self, text, y, font=constants.TEXT_FONT, color=constants.WHITE):
        """Draw centered text at y position"""
        text_surf = font.render(text, True, color)
        self.screen.blit(text_surf, (self.width // 2 - text_surf.get_width() // 2, y))
    
    def draw_timer(self, game_time):
        """Draw countdown timer with effects"""
        minutes = game_time // 60
        seconds = game_time % 60
        timer_text = f"TIME: {minutes:02d}:{seconds:02d}"
        
        # Color changes in last 10 seconds
        color = constants.RED if game_time < 10 * 60 else constants.YELLOW
        timer_surf = constants.TIMER_FONT.render(timer_text, True, color)
        
        # Flashing effect in last 5 seconds
        if game_time % 20 < 10 and game_time < 5 * 60:
            flash_color = constants.WHITE if game_time % 40 < 20 else constants.BLACK
            flash_surf = constants.TIMER_FONT.render(timer_text, True, flash_color)
            self.screen.blit(flash_surf, (self.width - flash_surf.get_width() - 20, 85))
        else:
            self.screen.blit(timer_surf, (self.width - timer_surf.get_width() - 20, 85))
    
    def draw_routes(self, routes, cities, toll_costs):
        """Draw hyperspace lanes between cities"""
        for i, j in routes:
            start = (cities[i].x, cities[i].y)
            end = (cities[j].x, cities[j].y)
            toll = toll_costs[(i, j)]
            
            # Draw dashed line
            dx = end[0] - start[0]
            dy = end[1] - start[1]
            length = (dx**2 + dy**2)**0.5
            
            if length > 0:
                unit_x, unit_y = dx / length, dy / length
                for pos in range(0, int(length), 15):
                    s_x = start[0] + pos * unit_x
                    s_y = start[1] + pos * unit_y
                    e_x = start[0] + min(pos + 10, length) * unit_x
                    e_y = start[1] + min(pos + 10, length) * unit_y
                    pygame.draw.line(self.screen, constants.GRAY, (s_x, s_y), (e_x, e_y), 2)
            
            # Draw toll cost label
            mid_x = (start[0] + end[0]) // 2
            mid_y = (start[1] + end[1]) // 2 + 15
            toll_text = constants.SMALL_FONT.render(f"{toll} ETH", True, constants.RED)
            self.screen.blit(toll_text, (mid_x - toll_text.get_width() // 2, mid_y))
    
    def draw_game_over_screen(self, score, time_up=False):
        """Draw game over overlay"""
        # Semi-transparent overlay
        pygame.draw.rect(self.screen, constants.BLACK, (self.width // 2 - 250, self.height // 2 - 100, 500, 250))
        pygame.draw.rect(self.screen, constants.GOLD, (self.width // 2 - 250, self.height // 2 - 100, 500, 250), 3)
        
        # Game over message
        if time_up:
            end_text = constants.TITLE_FONT.render("TIME'S UP! TIE FIGHTERS ARRIVED!", True, constants.RED)
        else:
            end_text = constants.TITLE_FONT.render("Game Over! Out of Money!", True, constants.RED)
        
        self.screen.blit(end_text, (self.width // 2 - end_text.get_width() // 2, self.height // 2 - 50))
        
        # Final score
        score_text = constants.TEXT_FONT.render(f"Final Score: {score}", True, constants.WHITE)
        self.screen.blit(score_text, (self.width // 2 - score_text.get_width() // 2, self.height // 2 + 10))