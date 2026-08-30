# basically this is the agent's "brain".
# agent isse use karega to make decisions based on the current state of the game and the agent's personality.
# It will also be used to store the agent's memory of past events and interactions with other agents.

from backend.memory.episodic_memory import EpisodicMemory
from backend.social.social_model import SocialModel

class Agent:
    def __init__(self, name, role, players, personality):
        self.name = name
        self.role = role
        self.players = players
        # Lets see if we add DTS or just make a default personality
        self.personality = personality 
        
        # eventually we want episodic memory and a trust/suspixion basedd soccial_model
        self.memory = EpisodicMemory()
        self.social = SocialModel(players)
    
    def remember(self, text):
        self.memory.add(text)