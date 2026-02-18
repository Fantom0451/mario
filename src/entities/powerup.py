import pygame
from src.config import *

class PowerUp:
    def __init__(self, x, y, type_name):
        self.rect = pygame.Rect(x, y, 24, 24)
        self.type = type_name
        self.collected = False
        self.animation_time = 0
    
    def update(self, dt):
        self.animation_time += dt
    
    def check_collision(self, player, particle_system):
        if not self.collected and self.rect.colliderect(player.rect):
            self.collected = True
            self._apply_effect(player)
            particle_system.emit(self.rect.centerx, self.rect.centery, self._get_color(), 20)
            return True
        return False
    
    def _apply_effect(self, player):
        if self.type == "speed":
            player.speed_boost = 1.5
            player.boost_timer = 5.0
        elif self.type == "jump":
            player.jump_boost = 1.3
            player.boost_timer = 5.0
    
    def _get_color(self):
        colors = {
            "speed": (0, 255, 255),
            "jump": (255, 0, 255)
        }
        return colors.get(self.type, (255, 255, 255))
    
    def draw(self, screen, camera):
        if not self.collected:
            import math
            offset_y = math.sin(self.animation_time * 4) * 3
            pos = camera.apply(self.rect)
            color = self._get_color()
            pygame.draw.rect(screen, color, (pos.x, pos.y + int(offset_y), pos.width, pos.height))
