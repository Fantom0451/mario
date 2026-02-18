import pygame
from src.config import *
from src.systems.physics import SpatialHash
from src.entities.entity import Coin, Enemy
from src.entities.powerup import PowerUp
from src.entities.checkpoint import Checkpoint
from src.entities.blocks import QuestionBlock, Brick, Pipe, Flag

class Level:
    def __init__(self):
        self.platforms = self._generate_platforms()
        self.coins = self._generate_coins()
        self.enemies = self._generate_enemies()
        self.powerups = self._generate_powerups()
        self.checkpoints = self._generate_checkpoints()
        self.question_blocks = self._generate_question_blocks()
        self.bricks = self._generate_bricks()
        self.pipes = self._generate_pipes()
        self.flag = Flag(LEVEL_WIDTH - 200, 550)
        self.spatial_hash = SpatialHash(cell_size=150)
        self._rebuild_spatial_hash()
    
    def _rebuild_spatial_hash(self):
        self.spatial_hash.clear()
        for platform in self.platforms:
            self.spatial_hash.insert(platform, platform)
    
    def get_all_solid_platforms(self):
        all_platforms = self.platforms.copy()
        
        for block in self.question_blocks:
            if not block.hit or True:
                all_platforms.append(block.rect)
        
        for brick in self.bricks:
            if not brick.broken:
                all_platforms.append(brick.rect)
        
        for pipe in self.pipes:
            all_platforms.append(pipe.rect)
        
        return all_platforms
    
    def _generate_platforms(self):
        platforms = [
            pygame.Rect(0, 550, LEVEL_WIDTH, 50),
        ]
        
        for i in range(0, LEVEL_WIDTH, 250):
            if i > 0 and i < LEVEL_WIDTH - 300:
                height = 450 - (i % 400)
                platforms.append(pygame.Rect(i, height, 150, 20))
        
        platforms.extend([
            pygame.Rect(800, 400, 200, 20),
            pygame.Rect(1200, 300, 150, 20),
            pygame.Rect(1500, 350, 100, 20),
            pygame.Rect(1800, 250, 200, 20),
            pygame.Rect(2200, 400, 150, 20),
            pygame.Rect(2600, 300, 200, 20),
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
            Enemy(400, 518, 350, 550),
            Enemy(900, 368, 850, 980),
            Enemy(1300, 268, 1250, 1430),
            Enemy(1900, 218, 1850, 2080),
            Enemy(2300, 368, 2250, 2430),
        ]
    
    def _generate_powerups(self):
        return [
            PowerUp(600, 300, "speed"),
            PowerUp(1400, 250, "jump"),
            PowerUp(2000, 350, "star"),
            PowerUp(2400, 350, "speed"),
        ]
    
    def _generate_checkpoints(self):
        return [
            Checkpoint(1000, 490),
            Checkpoint(2000, 490),
        ]
    
    def _generate_question_blocks(self):
        blocks = []
        for i in range(300, LEVEL_WIDTH - 300, 400):
            blocks.append(QuestionBlock(i, 350, "coin"))
            blocks.append(QuestionBlock(i + 100, 350, "powerup"))
            if i % 800 == 300:
                blocks.append(QuestionBlock(i + 200, 350, "1up"))
        return blocks
    
    def _generate_bricks(self):
        bricks = []
        for i in range(350, LEVEL_WIDTH - 300, 400):
            for j in range(3):
                bricks.append(Brick(i + j * 32, 350, breakable=True))
        return bricks
    
    def _generate_pipes(self):
        return [
            Pipe(500, 550, 2, has_secret=True),
            Pipe(1100, 550, 3, has_secret=False),
            Pipe(1700, 550, 2, has_secret=True),
            Pipe(2500, 550, 4, has_secret=False),
        ]
    
    def update(self, dt, player, particle_system):
        for enemy in self.enemies:
            enemy.update(dt)
            if enemy.check_collision(player, particle_system):
                if player.lives <= 0:
                    return "game_over"
        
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
        
        for block in self.question_blocks:
            block.update(dt)
            block.check_hit(player, particle_system)
        
        for brick in self.bricks:
            brick.update(dt)
            brick.check_hit(player, particle_system)
        
        for pipe in self.pipes:
            pipe.update(dt)
        
        if self.flag.check_touch(player, particle_system):
            player.score += 5000
            return "level_complete"
        
        return None
    
    def check_pipe_enter(self, player, keys, particle_system):
        for pipe in self.pipes:
            if pipe.check_enter(player, keys):
                pipe.enter_pipe(player, particle_system)
                return True
        return False
    
    def draw(self, screen, camera):
        for platform in self.platforms:
            pos = camera.apply(platform)
            pygame.draw.rect(screen, COLOR_PLATFORM, pos)
        
        for pipe in self.pipes:
            pipe.draw(screen, camera)
        
        for brick in self.bricks:
            brick.draw(screen, camera)
        
        for block in self.question_blocks:
            block.draw(screen, camera)
        
        for checkpoint in self.checkpoints:
            checkpoint.draw(screen, camera)
        
        for coin in self.coins:
            coin.draw(screen, camera)
        
        for powerup in self.powerups:
            powerup.draw(screen, camera)
        
        for enemy in self.enemies:
            enemy.draw(screen, camera)
        
        self.flag.draw(screen, camera)
