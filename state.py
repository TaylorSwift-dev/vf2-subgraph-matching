class State:

    def __init__(self):
        self.mapping = {}
        self.reverse = {}

    def add(self, p, t):
        self.mapping[p] = t
        self.reverse[t] = p

    def remove(self, p, t):
        del self.mapping[p]
        del self.reverse[t]

    def is_mapped_pattern(self, p):
        return p in self.mapping

    def is_mapped_target(self, t):
        return t in self.reverse