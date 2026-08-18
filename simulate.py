from collections import Counter
from backend.environment.state import GameState 
from backend.environment.ground_truth import ROLES 
from backend.agents.agent import Agent 
from backend.reasoning.planner import choose_intent 
from backend.reasoning.dialogue import render_dialogue 
from backend.reasoning.voting import choose_vote

players = list(ROLES.keys())
state = GameState(players)
agents = {
    p: Agent(
        p,
        ROLES[p],
        players,
        "logical"
    )
    for p in players
}

# Seed some suspicion
agents["Suhani"].social.increase_suspicion("Lavanya", 0.2)
agents["Divyanka"].social.increase_suspicion("Lavanya", 0.2)
agents["Akanksha"].social.increase_suspicion("Lavanya", 0.2)

print("\n--- Discussion ---")

for name, agent in agents.items():
    if not state.is_alive(name):
        continue
    decision = choose_intent(agent, state.alive)
    text = render_dialogue(agent, decision)

    print(f"{name}: {text}")
    state.disscussion.append(f"{name}: {text}")

print("\n--- Voting ---")

votes = {}
for name, agent in agents.items():
    if not state.is_alive(name):
        continue

    vote = choose_vote(agent, state.alive)
    votes[name] = vote
    print(f"{name}: {vote}")

winner = Counter(votes.values()).most_common(1)[0][0]
state.eliminate(winner)

print(f"\nEliminated: {winner}")
print(f"Role: {ROLES[winner]}")
