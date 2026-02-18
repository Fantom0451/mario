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
        elif self.type == "star":
            player.invincible_timer = 8.0
    
    def _get_color(self):
        colors = {
            "speed": (0, 255, 255),
            "jump": (255, 0, 255),
            "star": (255, 215, 0)
        }
        return colors.get(self.type, (255, 255, 255))
    
    def draw(self, screen, camera):
        if not self.collected:
            import math
            offset_y = math.sin(self.animation_time * 4) * 3
            pos = camera.apply(self.rect)
            color = self._get_color()
            
            if self.type == "star":
                points = []
                for i in range(5):
                    angle = (i * 144 - 90) * 3.14159 / 180
                    x = pos.centerx + math.cos(angle) * 12
                    y = pos.centery + int(offset_y) + math.sin(angle) * 12
                    points.append((x, y))
                pygame.draw.polygon(screen, color, points)
            else:
                pygame.draw.rect(screen, color, (pos.x, pos.y + int(offset_y), pos.width, pos.height))
