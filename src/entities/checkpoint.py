import pygame
from src.config import *

class Checkpoint:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 40, 60)
        self.activated = False
        self.animation_time = 0
    
    def update(self, dt):
        self.animation_time += dt
    
    def check_collision(self, player, particle_system):
        if not self.activated and self.rect.colliderect(player.rect):
            self.activated = True
            particle_system.emit(self.rect.centerx, self.rect.centery, (0, 255, 0), 30)
            return True
        return False
    
    def draw(self, screen, camera):
        pos = camera.apply(self.rect)
        color = (0, 255, 0) if self.activated else (100, 100, 100)
        
        pygame.draw.rect(screen, color, pos, 3)
        
        if self.activated:
            import math
            pulse = abs(math.sin(self.animation_time * 5))
            inner_rect = pos.inflate(-10, -10)
            inner_color = tuple(int(c * pulse) for c in (0, 255, 0))
            pygame.draw.rect(screen, inner_color, inner_rect)
