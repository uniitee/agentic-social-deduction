# abhi only test environment so no llm

from backend.reasoning.intents import Intent

def choose_intent(agent, alive_players):
    candidates = {
        p: s for p, s in agent.social.suspicion.items()
        if p in alive_players and p != agent.name
    }

    if not candidates:
        return {"intent": Intent.QUESION}
    
    target = max(candidates, key = candidates.get)

    if candidates[target] > 0.6:
        return {"intent": Intent.ACCUSE, "target": target}

    return {"intent": Intent.QUESION, "target" : target}