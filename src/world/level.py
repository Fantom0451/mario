import pygame
from src.config import *
from src.systems.physics import SpatialHash
from src.entities.entity import Coin, Enemy
from src.entities.powerup import PowerUp
from src.entities.checkpoint import Checkpoint

class Level:
    def __init__(self):
        self.platforms = self._generate_platforms()
        self.coins = self._generate_coins()
        self.enemies = self._generate_enemies()
        self.powerups = self._generate_powerups()
        self.checkpoints = self._generate_checkpoints()
        self.spatial_hash = SpatialHash(cell_size=150)
        self._rebuild_spatial_hash()
    
    def _rebuild_spatial_hash(self):
        self.spatial_hash.clear()
        for platform in self.platforms:
            self.spatial_hash.insert(platform, platform)
    
    def get_nearby_platforms(self, rect):
        return self.spatial_hash.query(rect)
    
    def _generate_platforms(self):
        platforms = [
            pygame.Rect(0, 550, LEVEL_WIDTH, 50),
        ]
        
        for i in range(0, LEVEL_WIDTH, 250):
            if i > 0:
                height = 450 - (i % 400)
                platforms.append(pygame.Rect(i, height, 150, 20))
        
        platforms.extend([
            pygame.Rect(800, 400, 200, 20),
            pygame.Rect(1200, 300, 150, 20),
            pygame.Rect(1500, 350, 100, 20),
            pygame.Rect(1800, 250, 200, 20),
            pygame.Rect(2200, 400, 150, 20),
            pygame.Rect(2600, 300, 200, 20),
            pygame.Rect(3000, 450, 150, 20),
        ])
        
        return platforms
    
    def _generate_coins(self):
        coins = []
        for i in range(5, LEVEL_WIDTH - 100, 300):
            coins.append(Coin(i + 50, 200))
            coins.append(Coin(i + 150, 300))
        return coins
    
    def _generate_enemies(self):
        return [
            Enemy(200, 518, 200, 400),
            Enemy(800, 368, 800, 980),
            Enemy(1200, 268, 1200, 1330),
            Enemy(1800, 218, 1800, 1980),
            Enemy(2200, 368, 2200, 2330),
        ]
    
    def _generate_powerups(self):
        return [
            PowerUp(600, 300, "speed"),
            PowerUp(1400, 250, "jump"),
            PowerUp(2400, 350, "speed"),
        ]
    
    def _generate_checkpoints(self):
        return [
            Checkpoint(1000, 490),
            Checkpoint(2000, 490),
            Checkpoint(3000, 490),
        ]
    
    def update(self, dt, player, particle_system):
        for enemy in self.enemies:
            enemy.update(dt)
            if enemy.check_collision(player, particle_system):
                return True
        
        for coin in self.coins:
            coin.update(dt)
            coin.check_collision(player, particle_system)
        
        for powerup in self.powerups:
            powerup.update(dt)
            powerup.check_collision(player, particle_system)
        
        for checkpoint in self.checkpoints:
            checkpoint.update(dt)
            if checkpoint.check_collision(player, particle_system):
                player.last_checkpoint = checkpoint.rect.centerx
        
        return False
    
    def draw(self, screen, camera):
        for platform in self.platforms:
            pos = camera.apply(platform)
            pygame.draw.rect(screen, COLOR_PLATFORM, pos)
        
        for checkpoint in self.checkpoints:
            checkpoint.draw(screen, camera)
        
        for coin in self.coins:
            coin.draw(screen, camera)
        
        for powerup in self.powerups:
            powerup.draw(screen, camera)
        
        for enemy in self.enemies:
            enemy.draw(screen, camera)
