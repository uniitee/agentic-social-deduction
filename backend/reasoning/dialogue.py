from backend.reasoning.intents import Intent

def render_dialogue(agent, decision):
    intent = decision["intent"]
    if intent == Intent.ACCUSE:
        return f"I suspect {decision["target"]} based on earlier behavior."

    if intent == Intent.QUESION:
        return f"{decision["target"]}, can you explain your previous action?"

    return "I need more information."