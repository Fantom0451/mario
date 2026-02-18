import pygame
from src.config import *

class QuestionBlock:
    def __init__(self, x, y, content="coin"):
        self.rect = pygame.Rect(x, y, 32, 32)
        self.content = content
        self.hit = False
        self.animation_time = 0
        self.bump_offset = 0
    
    def update(self, dt):
        self.animation_time += dt
        
        if self.bump_offset > 0:
            self.bump_offset -= 200 * dt
            if self.bump_offset < 0:
                self.bump_offset = 0
    
    def hit_block(self, player, particle_system):
        if not self.hit:
            self.hit = True
            self.bump_offset = 10
            
            if self.content == "coin":
                player.score += 10
                particle_system.emit(self.rect.centerx, self.rect.top, COLOR_COIN, 20)
            elif self.content == "powerup":
                player.score += 100
                particle_system.emit(self.rect.centerx, self.rect.top, (255, 0, 255), 30)
            elif self.content == "1up":
                player.lives += 1
                player.score += 1000
                particle_system.emit(self.rect.centerx, self.rect.top, (0, 255, 0), 40)
    
    def check_hit(self, player, particle_system):
        if not self.hit and self.rect.colliderect(player.rect):
            if player.physics.vel_y < 0 and player.rect.top < self.rect.bottom < player.rect.centery:
                self.hit_block(player, particle_system)
    
    def draw(self, screen, camera):
        pos = camera.apply(self.rect)
        pos.y -= int(self.bump_offset)
        
        if not self.hit:
            import math
            pulse = abs(math.sin(self.animation_time * 3))
            color = tuple(int(c * (0.8 + pulse * 0.2)) for c in COLOR_QUESTION_BLOCK)
            pygame.draw.rect(screen, color, pos)
            pygame.draw.rect(screen, (255, 255, 0), pos, 3)
            
            font = pygame.font.Font(None, 36)
            text = font.render("?", True, (255, 255, 255))
            text_rect = text.get_rect(center=pos.center)
            screen.blit(text, text_rect)
        else:
            pygame.draw.rect(screen, COLOR_BRICK, pos)
            pygame.draw.rect(screen, (100, 50, 20), pos, 2)


class Brick:
    def __init__(self, x, y, breakable=True):
        self.rect = pygame.Rect(x, y, 32, 32)
        self.breakable = breakable
        self.broken = False
        self.bump_offset = 0
    
    def update(self, dt):
        if self.bump_offset > 0:
            self.bump_offset -= 200 * dt
            if self.bump_offset < 0:
                self.bump_offset = 0
    
    def hit_block(self, player, particle_system):
        if self.breakable and not self.broken:
            self.broken = True
            player.score += 50
            particle_system.emit(self.rect.centerx, self.rect.centery, COLOR_BRICK, 40)
        else:
            self.bump_offset = 10
    
    def check_hit(self, player, particle_system):
        if not self.broken and self.rect.colliderect(player.rect):
            if player.physics.vel_y < 0 and player.rect.top < self.rect.bottom < player.rect.centery:
                self.hit_block(player, particle_system)
    
    def draw(self, screen, camera):
        if not self.broken:
            pos = camera.apply(self.rect)
            pos.y -= int(self.bump_offset)
            
            pygame.draw.rect(screen, COLOR_BRICK, pos)
            
            for i in range(2):
                for j in range(2):
                    brick_rect = pygame.Rect(pos.x + i * 16, pos.y + j * 16, 16, 16)
                    pygame.draw.rect(screen, (150, 70, 30), brick_rect, 1)


class Pipe:
    def __init__(self, x, y, height=2, has_secret=False):
        self.rect = pygame.Rect(x, y - height * 32, 64, height * 32)
        self.height = height
        self.has_secret = has_secret
        self.enter_cooldown = 0
    
    def update(self, dt):
        if self.enter_cooldown > 0:
            self.enter_cooldown -= dt
    
    def check_enter(self, player, keys):
        if self.enter_cooldown > 0:
            return False
        
        if self.rect.colliderect(player.rect):
            if self.has_secret and (keys[pygame.K_DOWN] or keys[pygame.K_s]):
                if player.physics.on_ground:
                    self.enter_cooldown = 1.0
                    return True
        return False
    
    def enter_pipe(self, player, particle_system):
        player.score += 500
        particle_system.emit(self.rect.centerx, self.rect.top, (0, 255, 0), 30)
        player.rect.x = self.rect.right + 100
        player.rect.y = self.rect.top - 50
    
    def draw(self, screen, camera):
        pos = camera.apply(self.rect)
        
        pygame.draw.rect(screen, (0, 180, 0), pos)
        pygame.draw.rect(screen, (0, 120, 0), pos, 3)
        
        lip_rect = pygame.Rect(pos.x - 4, pos.y, pos.width + 8, 8)
        pygame.draw.rect(screen, (0, 200, 0), lip_rect)
        pygame.draw.rect(screen, (0, 140, 0), lip_rect, 2)
        
        center_x = pos.centerx
        pygame.draw.line(screen, (0, 120, 0), (center_x, pos.y), (center_x, pos.bottom), 3)
        
        if self.has_secret:
            import math
            pulse = abs(math.sin(pygame.time.get_ticks() * 0.005))
            arrow_color = tuple(int(c * (0.6 + pulse * 0.4)) for c in (255, 255, 0))
            arrow_y = pos.centery
            pygame.draw.polygon(screen, arrow_color, [
                (pos.centerx, arrow_y + 10),
                (pos.centerx - 6, arrow_y),
                (pos.centerx + 6, arrow_y)
            ])


class Flag:
    def __init__(self, x, y):
        self.pole_rect = pygame.Rect(x, y - 300, 8, 300)
        self.flag_rect = pygame.Rect(x + 8, y - 280, 40, 30)
        self.touched = False
    
    def check_touch(self, player, particle_system):
        if not self.touched and (self.pole_rect.colliderect(player.rect) or self.flag_rect.colliderect(player.rect)):
            self.touched = True
            player.score += 1000
            particle_system.emit(self.flag_rect.centerx, self.flag_rect.centery, (255, 0, 0), 50)
            return True
        return False
    
    def draw(self, screen, camera):
        pole_pos = camera.apply(self.pole_rect)
        flag_pos = camera.apply(self.flag_rect)
        
        pygame.draw.rect(screen, (200, 200, 200), pole_pos)
        
        pygame.draw.polygon(screen, (255, 0, 0), [
            (flag_pos.left, flag_pos.top),
            (flag_pos.right, flag_pos.centery),
            (flag_pos.left, flag_pos.bottom)
        ])
        
        pygame.draw.circle(screen, (255, 215, 0), (pole_pos.centerx, pole_pos.top), 6)
