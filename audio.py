"""
Audio management for Star Wars Trade Route Game
"""
import pygame
import os

class AudioManager:
    """Handles all game audio"""
    
    def __init__(self):
        self.intro_sound = None
        self.background_sound = None
        self.click_sound = None
        self._load_sounds()
    
    def _load_sounds(self):
        """Load all sound files"""
        try:
            if os.path.exists("assets/intro.mp3"):
                self.intro_sound = pygame.mixer.Sound("assets/intro.mp3")
            if os.path.exists("assets/background.mp3"):
                self.background_sound = pygame.mixer.Sound("assets/background.mp3")
            if os.path.exists("assets/click.mp3"):
                self.click_sound = pygame.mixer.Sound("assets/click.mp3")
        except pygame.error:
            print("Warning: Could not load sound files. Running without audio.")
    
    def play_intro(self, loop=False):
        """Play intro music"""
        if self.intro_sound:
            self.intro_sound.play(-1 if loop else 0)
    
    def play_background(self, loop=True):
        """Play background music"""
        if self.background_sound:
            self.background_sound.play(-1 if loop else 0)
    
    def play_click(self):
        """Play click sound effect"""
        if self.click_sound:
            self.click_sound.play()
    
    def stop_intro(self):
        """Stop intro music"""
        if self.intro_sound:
            self.intro_sound.stop()
    
    def stop_background(self):
        """Stop background music"""
        if self.background_sound:
            self.background_sound.stop()
    
    def stop_all(self):
        """Stop all sounds"""
        self.stop_intro()
        self.stop_background()