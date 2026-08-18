def choose_vote(agent, alive_players):
    candidates = {
        p: s
        for p,s in agent.social.suspicion.items()
        if p in alive_players and p!= agent.name
    }

    return max(candidates, key=candidates.get)