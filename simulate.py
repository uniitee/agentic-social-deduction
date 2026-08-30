from collections import Counter
from backend.environment.state import GameState 
from backend.environment.ground_truth import ROLES 
from backend.environment.events import Event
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

# Temporary Scaffolding to seed some suspicion
# To be removed when social model becomes event driven
agents["A"].social.increase_suspicion("D", 0.2)
agents["B"].social.increase_suspicion("D", 0.2)
agents["C"].social.increase_suspicion("E", 0.2)
agents["D"].social.increase_suspicion("A", 0.2)
agents["E"].social.increase_suspicion("D", 0.2)
agents["F"].social.increase_suspicion("E", 0.2)


while True:
    print(f"\n==== ROUND {state.round} ====")

    print("\n--- Discussion ---")
    for name, agent in agents.items():
        if not state.is_alive(name):
            continue
        decision = choose_intent(agent, state.alive)
        text = render_dialogue(agent, decision)

        print(f"{name}: {text}")
        state.disscussion.append(f"{name}: {text}")

        # Recording discussion Events
        state.add_event(
            Event(
                round = state.round,
                type = "discussion",
                actor = name,
                target=decision.get("target"),
                message=text
            )
        )

    # To Be Added : LLM -> after discusstion suspition/Trust/memory Update -> SAG -> Loop -> Voting

    print("\n--- Voting ---")
    votes = {}
    for name, agent in agents.items():
        if not state.is_alive(name):
            continue

        vote = choose_vote(agent, state.alive)
        votes[name] = vote

        # to record the votes for episodic memory
        state.add_event(
            Event(
                round = state.round,
                type = "vote",
                actor = name,
                target = vote
            )
        )
        print(f"{name}: {vote}")
    
    # Finding Moast Voted Plyer
    vote_counts = Counter(votes.values())
    # What if Two layers have same votes -> no Elemination and next round
    eliminated = vote_counts.most_common(1)[0][0]
    state.eliminate(eliminated)

    # recording elimination
    state.add_event(
        Event(
            round = state.round,
            type = "elimination",
            actor = "game",
            target = eliminated,
            message = f"{eliminated} was eliminated"
        )
    )

    print(f"\nEliminated: {eliminated}")
    print(f"Role: {ROLES[eliminated]}")

    # Checking Win Condition for Ending the game
    winner = state.check_winner(ROLES)
    if winner:
        print("\n================")
        if winner == "villagers":
            print("VILLAGERS WIN!\nVillagers have Successfully Eliminated the Mafia")
        else:
            print("WereWOLF WINS\nVillagers failed to protect village.")
            break
        print("\n================")
        break

    # Next Round
    state.next_round()

print("\n====EVENT LOG====")
for event in state.events:
    print(event)