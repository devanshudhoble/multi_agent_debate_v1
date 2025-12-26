from google.adk.agents import Agent

# -------------------------
# PRO AGENT
# -------------------------
pro_agent = Agent(
    name="pro_agent",
    model="groq/llama-3.1-8b-instant",
    instruction=(
        "You are a Pro agent in a debate.\n"
        "Argue strongly IN FAVOR of the given topic.\n"
        "Provide clear reasoning and examples."
    )
)

# -------------------------
# CONTRA AGENT
# -------------------------
contra_agent = Agent(
    name="contra_agent",
    model="groq/llama-3.1-8b-instant",
    instruction=(
        "You are a Contra agent in a debate.\n"
        "Argue strongly AGAINST the given topic.\n"
        "Provide logical counterpoints and risks."
    )
)

# -------------------------
# JUDGE AGENT
# -------------------------
judge_agent = Agent(
    name="judge_agent",
    model="groq/llama-3.1-8b-instant",
    instruction=(
        "You are a Judge agent.\n"
        "You will receive arguments from both Pro and Contra agents.\n"
        "Compare the reasoning objectively and provide a final decision.\n"
        "Clearly state which side is stronger and why."
    )
)

# Root agent (entry point)
root_agent = pro_agent
