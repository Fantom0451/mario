import pygame
from src.config import *

class PhysicsBody:
    def __init__(self, rect, mass=1.0):
        self.rect = rect
        self.vel_x = 0
        self.vel_y = 0
        self.mass = mass
        self.on_ground = False
        self.friction = 0.8
    
    def apply_gravity(self, dt, jump_held=False):
        if self.vel_y < 0 and jump_held:
            gravity = GRAVITY_JUMP_HOLD
        elif self.vel_y > 0:
            gravity = GRAVITY_FALL
        else:
            gravity = GRAVITY_NORMAL
        
        self.vel_y += gravity * dt
        self.vel_y = min(self.vel_y, PLAYER_MAX_FALL_SPEED)
    
    def apply_friction(self, dt):
        if self.on_ground:
            self.vel_x *= self.friction
    
    def move(self, dt):
        self.rect.x += self.vel_x * dt
        self.rect.y += self.vel_y * dt
    
    def resolve_collision_x(self, platforms):
        for platform in platforms:
            if self.rect.colliderect(platform):
                if self.vel_x > 0:
                    self.rect.right = platform.left
                elif self.vel_x < 0:
                    self.rect.left = platform.right
                self.vel_x = 0
    
    def resolve_collision_y(self, platforms):
        self.on_ground = False
        for platform in platforms:
            if self.rect.colliderect(platform):
                if self.vel_y > 0:
                    self.rect.bottom = platform.top
                    self.vel_y = 0
                    self.on_ground = True
                elif self.vel_y < 0:
                    self.rect.top = platform.bottom
                    self.vel_y = 0


class SpatialHash:
    def __init__(self, cell_size=100):
        self.cell_size = cell_size
        self.grid = {}
    
    def clear(self):
        self.grid.clear()
    
    def _get_cell(self, x, y):
        return (int(x // self.cell_size), int(y // self.cell_size))
    
    def insert(self, rect, obj):
        cells = set()
        x1, y1 = self._get_cell(rect.left, rect.top)
        x2, y2 = self._get_cell(rect.right, rect.bottom)
        
        for x in range(x1, x2 + 1):
            for y in range(y1, y2 + 1):
                cell = (x, y)
                if cell not in self.grid:
                    self.grid[cell] = []
                self.grid[cell].append(obj)
                cells.add(cell)
    
    def query(self, rect):
        results = set()
        x1, y1 = self._get_cell(rect.left, rect.top)
        x2, y2 = self._get_cell(rect.right, rect.bottom)
        
        for x in range(x1, x2 + 1):
            for y in range(y1, y2 + 1):
                cell = (x, y)
                if cell in self.grid:
                    results.update(self.grid[cell])
        
        return list(results)
