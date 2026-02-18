import pygame
from src.config import *
from src.entities.player import Player
from src.world.level import Level
from src.world.camera import Camera
from src.systems.particle import ParticleSystem
from src.renderer import Renderer

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Mario")
        self.clock = pygame.time.Clock()
        self.running = True
        
        self.player = Player(100, 400)
        self.level = Level()
        self.camera = Camera()
        self.particle_system = ParticleSystem()
        self.renderer = Renderer(self.screen)
    
    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0
            self._handle_events()
            self._update(dt)
            self._render()
    
    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
    
    def _update(self, dt):
        keys = pygame.key.get_pressed()
        
        all_platforms = self.level.get_all_solid_platforms()
        self.player.update(dt, keys, all_platforms, self.particle_system)
        
        self.level.check_pipe_enter(self.player, keys, self.particle_system)
        
        result = self.level.update(dt, self.player, self.particle_system)
        
        if result == "game_over":
            self._reset_game()
        elif result == "level_complete":
            pass
        
        if self.player.rect.y > LEVEL_HEIGHT:
            self._respawn_player()
        
        self.camera.update(self.player)
        self.particle_system.update(dt)
    
    def _respawn_player(self):
        self.player.rect.x = self.player.last_checkpoint
        self.player.rect.y = 400
        self.player.physics.vel_x = 0
        self.player.physics.vel_y = 0
        self.player.speed_boost = 1.0
        self.player.jump_boost = 1.0
        self.player.boost_timer = 0
        self.player.dash_cooldown = 0
        self.player.can_dash = True
    
    def _reset_game(self):
        self.player = Player(100, 400)
        self.level = Level()
        self.camera = Camera()
        self.particle_system = ParticleSystem()
        self.renderer = Renderer(self.screen)
    
    def _render(self):
        self.renderer.draw_background()
        self.level.draw(self.screen, self.camera)
        self.renderer.draw_player(self.player, self.camera)
        self.particle_system.draw(self.screen, self.camera)
        self.renderer.draw_ui(self.player)
        
        pygame.display.flip()
