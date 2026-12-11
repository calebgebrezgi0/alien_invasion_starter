"""
Program Name: Alien Invasion - Track 1: Custom Mechanics
Author: Caleb Gebrezgi
Purpose: Stores all game settings
Starter Code: https://github.com/calebgebrezgi0/alien_invasion_starter.git
Date Updated: 11-12-2026
"""
from pathlib import Path
class Settings:
    """Holds the game's static and dynamic settings."""

    def __init__(self):
        """Set values that do not change during play."""
        # self.name: str = "Alien Invasion"
        self.name: str = "Alien Invasion - Track 1: Custom Mechanics"
        self.screen_w = 1200
        self.screen_h = 800
        self.FPS = 60
        self.bg_file = Path(__file__).parent / 'Assets' / 'images' / 'Starbasesnow.png'
        self.difficulty_scale = 1.1
        self.scores_file = Path(__file__).parent / 'Assets' / 'file' / 'scores.json'


        self.ship_file = Path(__file__).parent / 'Assets' / 'images' / 'ship2(no bg).png'
        self.ship_w = 40
        self.ship_h = 60
    

        self.bullet_file = Path(__file__).parent / 'Assets' / 'images' / 'laserBlast.png'
        self.laser_sound = Path(__file__).parent / 'Assets' / 'sound' / 'laser.mp3'
        self.impact_sound = Path(__file__).parent / 'Assets' / 'sound' / 'impactSound.mp3'

        self.alien_file = Path(__file__).parent / 'Assets' / 'images' / 'enemy_4.png'
        self.alien_w = 40
        self.alien_h = 40
        self.fleet_direction = 1

        self.button_w = 200
        self.button_h = 50
        self.button_color = (0, 135, 50)

        self.text_color = (255, 255, 255)
        self.button_font_size = 48
        self.HUD_font_size = 20
        self.font_file = Path(__file__).parent / 'Assets' / 'Fonts' / 'Silkscreen' / 'Silkscreen-Bold.ttf'

    def initialize_dynamic_settings(self):
        """Set values that reset at the start of each game."""
        self.ship_speed = 5
        self.starting_ship_count = 3

        self.bullet_w = 25
        self.bullet_h = 80
        self.bullet_speed = 7
        self.bullet_amount = 5

        self.fleet_speed = 2
        self.fleet_drop_speed = 40
        self.alien_points = 50

        # firing modes: normal (the original values) and rapid
        self.normal_bullet_speed = 7
        self.normal_bullet_amount = 5
        self.rapid_bullet_speed = 14
        self.rapid_bullet_amount = 10
        self.firing_mode = 'Normal'

        self.normal_fire_delay = 400  
        self.rapid_fire_delay = 100
        self.fire_delay = self.normal_fire_delay


    def increase_difficulty(self):
        """Scale up speeds when the player clears a level."""
        self.ship_speed *= self.difficulty_scale
        self.bullet_speed *= self.difficulty_scale
        self.fleet_speed *= self.difficulty_scale
        self.normal_bullet_speed *= self.difficulty_scale
        self.rapid_bullet_speed *= self.difficulty_scale