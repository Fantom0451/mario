import pygame
from src.config import *

class Renderer:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
    
    def draw_player(self, player, camera):
        pos = camera.apply(player.rect)
        
        if player.hit_cooldown > 0:
            import math
            if int(player.hit_cooldown * 10) % 2 == 0:
                return
        
        color = COLOR_PLAYER
        
        if player.invincible_timer > 0:
            import math
            rainbow = [
                (255, 0, 0), (255, 127, 0), (255, 255, 0),
                (0, 255, 0), (0, 0, 255), (75, 0, 130), (148, 0, 211)
            ]
            idx = int(pygame.time.get_ticks() / 100) % len(rainbow)
            color = rainbow[idx]
        elif player.boost_timer > 0:
            import math
            pulse = abs(math.sin(pygame.time.get_ticks() * 0.01))
            color = tuple(int(c * (0.7 + pulse * 0.3)) for c in COLOR_PLAYER)
        
        pygame.draw.rect(self.screen, color, pos, border_radius=4)
        
        hat_points = [
            (pos.centerx - 12, pos.top + 8),
            (pos.centerx + 12, pos.top + 8),
            (pos.centerx + 8, pos.top),
            (pos.centerx - 8, pos.top)
        ]
        pygame.draw.polygon(self.screen, (200, 0, 0), hat_points)
        
        mustache_y = pos.centery + 2
        if player.facing_right:
            pygame.draw.ellipse(self.screen, (80, 40, 20), 
                              (pos.centerx - 2, mustache_y, 12, 6))
        else:
            pygame.draw.ellipse(self.screen, (80, 40, 20), 
                              (pos.centerx - 10, mustache_y, 12, 6))
        
        eye_offset = 6 if player.facing_right else -6
        pygame.draw.circle(self.screen, (255, 255, 255), 
                         (pos.centerx + eye_offset, pos.centery - 4), 5)
        pygame.draw.circle(self.screen, (0, 0, 0), 
                         (pos.centerx + eye_offset + 2, pos.centery - 4), 3)
        
        button_y = pos.centery + 8
        pygame.draw.circle(self.screen, (255, 255, 255), (pos.centerx, button_y), 3)
        pygame.draw.circle(self.screen, (255, 255, 255), (pos.centerx, button_y + 8), 3)
    
    def draw_ui(self, player):
        score_text = self.font.render(f"Score: {player.score}", True, (0, 0, 0))
        self.screen.blit(score_text, (10, 10))
        
        lives_text = self.small_font.render(f"Lives: {player.lives}", True, (255, 0, 0))
        self.screen.blit(lives_text, (SCREEN_WIDTH - 100, 10))
        
        if player.boost_timer > 0:
            boost_text = self.small_font.render(f"Boost: {player.boost_timer:.1f}s", True, (255, 100, 0))
            self.screen.blit(boost_text, (10, 50))
        
        if player.invincible_timer > 0:
            inv_text = self.small_font.render(f"Star: {player.invincible_timer:.1f}s", True, (255, 215, 0))
            self.screen.blit(inv_text, (10, 75))
    
    def draw_background(self):
        for i in range(0, SCREEN_HEIGHT, 100):
            color_factor = 1 - (i / SCREEN_HEIGHT) * 0.3
            color = tuple(int(c * color_factor) for c in COLOR_SKY)
            pygame.draw.rect(self.screen, color, (0, i, SCREEN_WIDTH, 100))
