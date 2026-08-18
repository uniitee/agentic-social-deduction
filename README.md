# The flow We will be following:

1. Environment
> Make the world run first.

2. Agent state
> Give agents memory and trust.

3. Planner
> Choose intentions without LLM.

4. LLM dialogue
> Only generate wording.

5. Reflection
> Learn from the round.

6. Evaluation
> Measure improvement.

7. Frontend
> Pretty demo at the end.

# Setup
1. Initialize with uv (install uv from the website)
> uv init
2. Virtual Environment
> uv venv
3. install packages (for now)
> uv add pydantic rich 
4. Run scripts
> uv run backend/server.py