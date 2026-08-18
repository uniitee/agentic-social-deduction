from typing import Dict, List
class GameState:
    def __init__(self,players: List[str]):
        self.round = 1
        self.alive = set(players)
        self.disscussion: List[str] = []
        self.votes: Dict[str, str] = {}
        self.eliminated: List[str] = []

    def is_alive(self, name:str) -> bool:
        return name in self.alive

    def eliminate(self, name: str):
        self.alive.remove(name)
        self.eliminated.append(name)