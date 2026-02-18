import pygame
from src.config import *

class Renderer:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
    
    def draw_player(self, player, camera):
        pos = camera.apply(player.rect)
        color = COLOR_PLAYER
        
        if player.boost_timer > 0:
            import math
            pulse = abs(math.sin(pygame.time.get_ticks() * 0.01))
            color = tuple(int(c * (0.7 + pulse * 0.3)) for c in COLOR_PLAYER)
        
        pygame.draw.rect(self.screen, color, pos)
        
        if player.physics.vel_x != 0:
            eye_offset = 8 if player.physics.vel_x > 0 else -8
            pygame.draw.circle(self.screen, (255, 255, 255), 
                             (pos.centerx + eye_offset, pos.centery - 5), 4)
            pygame.draw.circle(self.screen, (0, 0, 0), 
                             (pos.centerx + eye_offset, pos.centery - 5), 2)
    
    def draw_ui(self, player):
        score_text = self.font.render(f"Score: {player.score}", True, (0, 0, 0))
        self.screen.blit(score_text, (10, 10))
        
        if player.boost_timer > 0:
            boost_text = self.small_font.render(f"Boost: {player.boost_timer:.1f}s", True, (255, 100, 0))
            self.screen.blit(boost_text, (10, 50))
    
    def draw_background(self):
        for i in range(0, SCREEN_HEIGHT, 100):
            color_factor = 1 - (i / SCREEN_HEIGHT) * 0.3
            color = tuple(int(c * color_factor) for c in COLOR_SKY)
            pygame.draw.rect(self.screen, color, (0, i, SCREEN_WIDTH, 100))
