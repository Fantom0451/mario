import pygame
from src.config import *

class Coin:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 20, 20)
        self.collected = False
        self.animation_time = 0
    
    def update(self, dt):
        self.animation_time += dt
    
    def check_collision(self, player, particle_system):
        if not self.collected and self.rect.colliderect(player.rect):
            self.collected = True
            player.score += 10
            particle_system.emit(self.rect.centerx, self.rect.centery, COLOR_PARTICLE_COIN, 15)
            return True
        return False
    
    def draw(self, screen, camera):
        if not self.collected:
            import math
            offset_y = math.sin(self.animation_time * 3) * 5
            pos = camera.apply(self.rect)
            pygame.draw.circle(screen, COLOR_COIN, (pos.centerx, pos.centery + int(offset_y)), 10)


import pygame
from src.config import *

class Enemy:
    def __init__(self, x, y, patrol_start, patrol_end):
        self.rect = pygame.Rect(x, y, 32, 32)
        self.patrol_start = patrol_start
        self.patrol_end = patrol_end
        self.speed = 50
        self.direction = 1
        self.alive = True
    
    def update(self, dt):
        if not self.alive:
            return
            
        self.rect.x += self.speed * self.direction * dt
        
        if self.rect.x >= self.patrol_end:
            self.direction = -1
        elif self.rect.x <= self.patrol_start:
            self.direction = 1
    
    def check_collision(self, player, particle_system):
        if not self.alive:
            return False
        
        if player.invincible_timer > 0:
            if self.rect.colliderect(player.rect):
                self.alive = False
                player.score += 100
                particle_system.emit(self.rect.centerx, self.rect.centery, COLOR_ENEMY, 30)
            return False
            
        if self.rect.colliderect(player.rect):
            if player.physics.vel_y > 0 and player.rect.bottom - 10 < self.rect.top:
                self.alive = False
                player.physics.vel_y = -PLAYER_JUMP_FORCE * 0.6
                player.score += 50
                particle_system.emit(self.rect.centerx, self.rect.centery, COLOR_ENEMY, 20)
                return False
            else:
                return player.take_damage()
        return False
    
    def draw(self, screen, camera):
        if self.alive:
            pos = camera.apply(self.rect)
            
            pygame.draw.ellipse(screen, COLOR_ENEMY, pos)
            
            eye_offset = 6 if self.direction > 0 else -6
            pygame.draw.circle(screen, (255, 255, 255), 
                             (pos.centerx + eye_offset, pos.centery - 5), 4)
            pygame.draw.circle(screen, (0, 0, 0), 
                             (pos.centerx + eye_offset, pos.centery - 5), 2)
            
            foot_y = pos.bottom - 5
            pygame.draw.circle(screen, (40, 160, 40), (pos.centerx - 8, foot_y), 5)
            pygame.draw.circle(screen, (40, 160, 40), (pos.centerx + 8, foot_y), 5)
