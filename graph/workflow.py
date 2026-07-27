from agents.health_agent import health_agent
from agents.meal_agent import meal_agent
from agents.recipe_agent import recipe_agent


def run_workflow(state):
    """
    Runs all AI agents in sequence.
    """

    # Health Analysis
    state = health_agent(state)

    # Meal Planning
    state = meal_agent(state)

    # Recipe Generation
    state = recipe_agent(state)

    return state