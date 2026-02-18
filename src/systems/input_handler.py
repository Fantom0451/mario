import pygame

class InputHandler:
    def __init__(self):
        self.keys_pressed = set()
        self.keys_just_pressed = set()
        self.keys_just_released = set()
    
    def update(self):
        self.keys_just_pressed.clear()
        self.keys_just_released.clear()
    
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            self.keys_pressed.add(event.key)
            self.keys_just_pressed.add(event.key)
        elif event.type == pygame.KEYUP:
            self.keys_pressed.discard(event.key)
            self.keys_just_released.add(event.key)
    
    def is_pressed(self, key):
        return key in self.keys_pressed
    
    def is_just_pressed(self, key):
        return key in self.keys_just_pressed
    
    def is_just_released(self, key):
        return key in self.keys_just_released
