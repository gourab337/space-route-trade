"""
Constants for Star Wars Trade Route Game
"""
import pygame

# Screen dimensions
WIDTH, HEIGHT = 1000, 700

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
RED = (255, 0, 0)
BLUE = (0, 100, 255)
GOLD = (255, 215, 0)
GRAY = (100, 100, 100)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)

# Game settings
INITIAL_MONEY = 500
GAME_DURATION = 60 * 60
FPS = 60

# Auto-initialize fonts on import (AFTER pygame.init())
def _init_fonts():
    global TITLE_FONT, TEXT_FONT, SMALL_FONT, TIMER_FONT
    TITLE_FONT = pygame.font.SysFont('courier', 36, bold=True)
    TEXT_FONT = pygame.font.SysFont('courier', 24)
    SMALL_FONT = pygame.font.SysFont('courier', 18)
    TIMER_FONT = pygame.font.SysFont('courier', 28, bold=True)

TITLE_FONT = None
TEXT_FONT = None
SMALL_FONT = None
TIMER_FONT = None

def init_constants():
    """Legacy function - auto-init handles fonts now"""
    _init_fonts()

# AUTO-INIT when imported (but needs pygame.init() first)