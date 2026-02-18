class Animation:
    def __init__(self, frames, frame_duration=0.1, loop=True):
        self.frames = frames
        self.frame_duration = frame_duration
        self.loop = loop
        self.current_frame = 0
        self.time_accumulator = 0
        self.finished = False
    
    def update(self, dt):
        if self.finished and not self.loop:
            return
        
        self.time_accumulator += dt
        
        if self.time_accumulator >= self.frame_duration:
            self.time_accumulator = 0
            self.current_frame += 1
            
            if self.current_frame >= len(self.frames):
                if self.loop:
                    self.current_frame = 0
                else:
                    self.current_frame = len(self.frames) - 1
                    self.finished = True
    
    def get_current_frame(self):
        return self.frames[self.current_frame]
    
    def reset(self):
        self.current_frame = 0
        self.time_accumulator = 0
        self.finished = False


class AnimationController:
    def __init__(self):
        self.animations = {}
        self.current_animation = None
        self.current_name = None
    
    def add_animation(self, name, animation):
        self.animations[name] = animation
    
    def play(self, name, force_restart=False):
        if self.current_name == name and not force_restart:
            return
        
        self.current_name = name
        self.current_animation = self.animations.get(name)
        if self.current_animation:
            self.current_animation.reset()
    
    def update(self, dt):
        if self.current_animation:
            self.current_animation.update(dt)
    
    def get_current_frame(self):
        if self.current_animation:
            return self.current_animation.get_current_frame()
        return None
