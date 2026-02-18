class Timer:
    def __init__(self, duration, callback=None, repeat=False):
        self.duration = duration
        self.callback = callback
        self.repeat = repeat
        self.time_left = duration
        self.active = True
    
    def update(self, dt):
        if not self.active:
            return False
        
        self.time_left -= dt
        
        if self.time_left <= 0:
            if self.callback:
                self.callback()
            
            if self.repeat:
                self.time_left = self.duration
            else:
                self.active = False
            
            return True
        
        return False
    
    def reset(self):
        self.time_left = self.duration
        self.active = True
    
    def stop(self):
        self.active = False


class TimerManager:
    def __init__(self):
        self.timers = []
    
    def add_timer(self, timer):
        self.timers.append(timer)
        return timer
    
    def create_timer(self, duration, callback=None, repeat=False):
        timer = Timer(duration, callback, repeat)
        self.timers.append(timer)
        return timer
    
    def update(self, dt):
        self.timers = [t for t in self.timers if t.active or t.repeat]
        for timer in self.timers:
            timer.update(dt)
    
    def clear(self):
        self.timers.clear()
