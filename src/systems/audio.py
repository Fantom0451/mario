import pygame

class AudioManager:
    def __init__(self):
        pygame.mixer.init()
        self.sounds = {}
        self.music_volume = 0.3
        self.sfx_volume = 0.5
    
    def load_sound(self, name, path):
        try:
            self.sounds[name] = pygame.mixer.Sound(path)
            self.sounds[name].set_volume(self.sfx_volume)
        except:
            pass
    
    def play_sound(self, name):
        if name in self.sounds:
            self.sounds[name].play()
    
    def set_sfx_volume(self, volume):
        self.sfx_volume = max(0, min(1, volume))
        for sound in self.sounds.values():
            sound.set_volume(self.sfx_volume)
