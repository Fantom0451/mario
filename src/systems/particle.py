import pygame
import random
from src.config import *
from src.utils.object_pool import ObjectPool

class Particle:
    def __init__(self):
        self.reset()
    
    def reset(self):
        self.x = 0
        self.y = 0
        self.vel_x = 0
        self.vel_y = 0
        self.color = (255, 255, 255)
        self.lifetime = 0.5
        self.age = 0
        self.size = 3
        self.active = False
    
    def init(self, x, y, color, lifetime=0.5):
        self.x = x
        self.y = y
        self.vel_x = random.uniform(-100, 100)
        self.vel_y = random.uniform(-200, -50)
        self.color = color
        self.lifetime = lifetime
        self.age = 0
        self.size = random.randint(2, 5)
        self.active = True
    
    def update(self, dt):
        if not self.active:
            return
        self.age += dt
        self.x += self.vel_x * dt
        self.y += self.vel_y * dt
        self.vel_y += GRAVITY_NORMAL * dt * 0.5
        
        if self.age >= self.lifetime:
            self.active = False
    
    def draw(self, screen, camera):
        if not self.active:
            return
        alpha = 1 - (self.age / self.lifetime)
        color = tuple(int(c * alpha) for c in self.color)
        pos = camera.apply(pygame.Rect(int(self.x), int(self.y), 0, 0))
        pygame.draw.circle(screen, color, (pos.x, pos.y), self.size)


class ParticleSystem:
    def __init__(self):
        self.pool = ObjectPool(Particle, initial_size=100)
    
    def emit(self, x, y, color, count=10):
        for _ in range(count):
            particle = self.pool.acquire()
            particle.init(x, y, color)
    
    def update(self, dt):
        for particle in self.pool.in_use[:]:
            particle.update(dt)
            if not particle.active:
                self.pool.release(particle)
    
    def draw(self, screen, camera):
        for particle in self.pool.in_use:
            particle.draw(screen, camera)
