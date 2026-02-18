class ObjectPool:
    def __init__(self, factory, initial_size=50):
        self.factory = factory
        self.available = [factory() for _ in range(initial_size)]
        self.in_use = []
    
    def acquire(self):
        if self.available:
            obj = self.available.pop()
        else:
            obj = self.factory()
        self.in_use.append(obj)
        return obj
    
    def release(self, obj):
        if obj in self.in_use:
            self.in_use.remove(obj)
            self.available.append(obj)
    
    def release_all(self):
        self.available.extend(self.in_use)
        self.in_use.clear()
