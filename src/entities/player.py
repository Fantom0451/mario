import pygame
from src.config import *
from src.systems.physics import PhysicsBody

class Player:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, PLAYER_WIDTH, PLAYER_HEIGHT)
        self.physics = PhysicsBody(self.rect)
        self.score = 0
        self.lives = 3
        self.coyote_timer = 0
        self.jump_buffer_timer = 0
        self.last_jump_pressed = False
        self.speed_boost = 1.0
        self.jump_boost = 1.0
        self.boost_timer = 0
        self.last_checkpoint = 100
        self.facing_right = True
        self.dash_cooldown = 0
        self.can_dash = True
        self.invincible_timer = 0
        self.hit_cooldown = 0
    
    def update(self, dt, keys, platforms, particle_system):
        if self.boost_timer > 0:
            self.boost_timer -= dt
            if self.boost_timer <= 0:
                self.speed_boost = 1.0
                self.jump_boost = 1.0
        
        if self.invincible_timer > 0:
            self.invincible_timer -= dt
        
        if self.hit_cooldown > 0:
            self.hit_cooldown -= dt
        
        if self.dash_cooldown > 0:
            self.dash_cooldown -= dt
            if self.dash_cooldown <= 0:
                self.can_dash = True
        
        prev_on_ground = self.physics.on_ground
        
        is_running = keys[pygame.K_LSHIFT]
        target_speed = PLAYER_RUN_SPEED if is_running else PLAYER_WALK_SPEED
        target_speed *= self.speed_boost
        
        move_input = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            move_input = -1
            self.facing_right = False
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            move_input = 1
            self.facing_right = True
        
        if move_input != 0:
            accel = PLAYER_ACCELERATION
            if not self.physics.on_ground:
                accel *= PLAYER_AIR_CONTROL
            
            if (move_input > 0 and self.physics.vel_x < 0) or (move_input < 0 and self.physics.vel_x > 0):
                accel = PLAYER_DECELERATION
            
            self.physics.vel_x += move_input * accel * dt
            
            if abs(self.physics.vel_x) > target_speed:
                self.physics.vel_x = move_input * target_speed
        else:
            if self.physics.on_ground:
                decel = PLAYER_DECELERATION * dt
                if abs(self.physics.vel_x) < decel:
                    self.physics.vel_x = 0
                elif self.physics.vel_x > 0:
                    self.physics.vel_x -= decel
                else:
                    self.physics.vel_x += decel
        
        jump_pressed = keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]
        
        if jump_pressed and not self.last_jump_pressed:
            self.jump_buffer_timer = JUMP_BUFFER_TIME
        
        self.last_jump_pressed = jump_pressed
        
        if self.physics.on_ground:
            self.coyote_timer = COYOTE_TIME
        else:
            self.coyote_timer -= dt
        
        if self.jump_buffer_timer > 0:
            self.jump_buffer_timer -= dt
            if self.coyote_timer > 0:
                jump_force = PLAYER_HIGH_JUMP_FORCE if is_running else PLAYER_JUMP_FORCE
                self.physics.vel_y = -jump_force * self.jump_boost
                self.physics.on_ground = False
                self.coyote_timer = 0
                self.jump_buffer_timer = 0
                particle_system.emit(self.rect.centerx, self.rect.bottom, COLOR_PARTICLE_JUMP, 8)
        
        self.physics.apply_gravity(dt, jump_pressed and self.physics.vel_y < 0)
        
        self.rect.x += self.physics.vel_x * dt
        self._check_collision_x(platforms)
        
        self.rect.y += self.physics.vel_y * dt
        self._check_collision_y(platforms)
        
        if self.physics.on_ground and not prev_on_ground:
            particle_system.emit(self.rect.centerx, self.rect.bottom, COLOR_PARTICLE_JUMP, 5)
    
    def _check_collision_x(self, platforms):
        for platform in platforms:
            if self.rect.colliderect(platform):
                if self.physics.vel_x > 0:
                    self.rect.right = platform.left
                elif self.physics.vel_x < 0:
                    self.rect.left = platform.right
    
    def _check_collision_y(self, platforms):
        self.physics.on_ground = False
        for platform in platforms:
            if self.rect.colliderect(platform):
                if self.physics.vel_y > 0:
                    self.rect.bottom = platform.top
                    self.physics.vel_y = 0
                    self.physics.on_ground = True
                elif self.physics.vel_y < 0:
                    self.rect.top = platform.bottom
                    self.physics.vel_y = 0
    
    def draw(self, screen):
        pygame.draw.rect(screen, COLOR_PLAYER, self.rect)

    def take_damage(self):
        if self.invincible_timer > 0 or self.hit_cooldown > 0:
            return False
        
        self.lives -= 1
        self.hit_cooldown = 2.0
        self.speed_boost = 1.0
        self.jump_boost = 1.0
        self.boost_timer = 0
        
        return self.lives <= 0
