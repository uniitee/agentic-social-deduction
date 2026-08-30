from typing import Dict, List
from backend.environment.events import Event

# The Game State Owns the game rules
# Ensures That the Agents do not decide when the game is over
class GameState:
    def __init__(self,players: List[str]):
        # if we are making multiple rounds or just one single time bounded round
        self.round = 1
        self.alive = set(players)
        self.disscussion: List[str] = []
        self.votes: Dict[str, str] = {}
        self.eliminated: List[str] = []
        # addition to store events for episodic memory
        self.events: List[str] = []

    def is_alive(self, name:str) -> bool:
        return name in self.alive

    def eliminate(self, name: str):
        if name in self.alive:
            self.alive.remove(name)
            self.eliminated.append(name)

    # Ensures renewal of disscussion and votes in each rounds
    def next_round(self):
        self.round += 1
        self.discussion: List[str] = []
        self.votes: Dict[str, str] = {}

    # Condition to decide winner (decieding factor for RL and reflection)
    def check_winner(self, roles):
        alive_werewolves = sum(
            1
            for player in self.alive
            if roles[player] == "werewolf"
        )
        alive_villagers = sum(
            1
            for player in self.alive
            if roles[player] == "villager"
        )
        if alive_werewolves == 0:
            return "villagers"
        if alive_werewolves >= alive_villagers:
            return "werewolf"
        return None
    
    def add_event(self, event):
        self.events.append(event)