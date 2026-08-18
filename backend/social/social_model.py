class SocialModel:
    def __init__(self, players):
        self.trust = {p: 0.5 for p in players}
        self.suspicion = {p: 0.5 for p in players}

    def increase_suspicion(self, player, delta=0.1):
        self.suspicion[player] += min(1.0, self.suspicion[player] + delta)
        self.trust[player] -= min(1.0, self.trust[player] + delta)
    
    def decrease_suspicion(self, player, delta=0.1):
        self.suspicion[player] -= min(1.0, self.suspicion[player] + delta)
        self.trust[player] += min(1.0, self.trust[player] + delta)