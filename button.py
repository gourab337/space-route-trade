"""
Button component for Star Wars Trade Route Game
"""
import pygame
import constants

class Button:
    """Interactive button component"""
    
    def __init__(self, text, x, y, w, h, color, action):
        self.text = text
        self.rect = pygame.Rect(x, y, w, h)
        self.color = color
        self.action = action
        self.hovered = False

    def draw(self, surface):
        """Draw button with hover effect"""
        hover_color = tuple(min(255, c + 40) for c in self.color) if self.hovered else self.color
        pygame.draw.rect(surface, hover_color, self.rect)
        pygame.draw.rect(surface, constants.WHITE, self.rect, 2)
        
        text_surf = constants.TEXT_FONT.render(self.text, True, constants.WHITE)
        if text_surf.get_width() > self.rect.w - 10:
            scale_font = pygame.font.SysFont('courier', 20)
            text_surf = scale_font.render(self.text, True, constants.WHITE)
        
        surface.blit(text_surf, (
            self.rect.x + (self.rect.w - text_surf.get_width()) // 2,
            self.rect.y + (self.rect.h - text_surf.get_height()) // 2
        ))

    def is_clicked(self, pos):
        """Check if button was clicked"""
        return self.rect.collidepoint(pos)

    def update_hover(self, pos):
        """Update hover state and return if hovered"""
        self.hovered = self.rect.collidepoint(pos)
        return self.hovered