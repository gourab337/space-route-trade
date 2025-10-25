"""
City (Planet) component for Star Wars Trade Route Game
"""
import pygame
import random
import constants

class City:
    """Represents a planet/city in the game"""
    
    def __init__(self, name, x, y):
        self.name = name
        self.x = x
        self.y = y
        self.inventory = 0
        self.price = random.randint(10, 50)

    def draw(self, surface, selected=False, hovered=False):
        """Draw planet with visual effects"""
        color = constants.GOLD if selected else constants.BLUE
        glow_color = constants.YELLOW if selected else constants.WHITE
        
        # Planet glow effect
        if selected:
            pygame.draw.circle(surface, glow_color, (self.x, self.y), 28, 3)
        elif hovered:
            pygame.draw.circle(surface, constants.ORANGE, (self.x, self.y), 28, 3)
        
        # Planet body
        pygame.draw.circle(surface, color, (self.x, self.y), 22)
        pygame.draw.circle(surface, constants.WHITE, (self.x, self.y), 22, 2)
        
        # Atmosphere rings
        pygame.draw.circle(surface, constants.GRAY, (self.x, self.y), 26, 1)
        pygame.draw.circle(surface, constants.GRAY, (self.x, self.y), 30, 1)
        
        # Name and price labels
        name_text = constants.SMALL_FONT.render(self.name, True, constants.WHITE)
        surface.blit(name_text, (self.x - name_text.get_width() // 2, self.y - 70))
        
        price_text = constants.SMALL_FONT.render(f"{self.price} ETH", True, constants.GOLD)
        surface.blit(price_text, (self.x - price_text.get_width() // 2, self.y + 35))

    def is_hovered(self, pos):
        """Check if mouse is hovering over planet"""
        return abs(self.x - pos[0]) < 30 and abs(self.y - pos[1]) < 30

    def is_clicked(self, pos):
        """Check if planet was clicked"""
        return abs(self.x - pos[0]) < 30 and abs(self.y - pos[1]) < 30
    
    def fluctuate_price(self, min_price=5):
        """Randomly adjust city price"""
        change = random.randint(-10, 10)
        self.price = max(min_price, self.price + change)