from google.adk.agents import LlmAgent
from .prompt import *
from .tools import *
from constants import AGENT_NAME, AGENT_DESCRIPTION, AGENT_MODEL

root_agent = LlmAgent(
    name=AGENT_NAME,
    model=AGENT_MODEL,
    description=AGENT_DESCRIPTION, 
    instruction=ROOT_AGENT_PROMPT,
    tools=[
        get_expenses,
        add_expense,
        update_expense,
        delete_expense,
        get_expenses_by_payment_method,
        total_monthly_expense_tool,
        highest_spending_category_tool,
        percentage_of_category_tool,
        expenses_above_amount_tool
    ]
)