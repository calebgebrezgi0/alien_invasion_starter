"""
Program Name: Alien Invasion - Track 1: Custom Mechanics
File: button.py
Author: Caleb Gebrezgi
Purpose: Adds the play button that starts the game.
Starter Code: https://github.com/calebgebrezgi0/alien_invasion_starter.git
Date Updated: 12-11-2026
"""
import pygame.font

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class Button:
    """A clickable button drawn in the center of the screen."""

    def __init__(self, game: 'AlienInvasion', msg):
        """Create the button rectangle and render its text."""
        self.game = game
        self.screen = game.screen
        self.boundaries = game.screen.get_rect()
        self.settings = game.settings
        self.font = pygame.font.Font(self.settings.font_file, 
            self.settings.button_font_size)
        self.rect = pygame.Rect(0,0, self.settings.button_w, self.settings.button_h)
        self.rect.center = self.boundaries.center
        self._prep_msg(msg)

    def _prep_msg(self, msg):
        """Render the button text and center it on the button."""
        self.msg_image = self.font.render(msg, True, self.settings.text_color, None)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw(self):
        """Draw the button and its text."""
        self.screen.fill(self.settings.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)

    def check_clicked(self, mouse_pos):
        """Return True if the mouse position is inside the button."""
        return self.rect.collidepoint(mouse_pos)