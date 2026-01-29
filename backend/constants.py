# Agent details
AGENT_NAME = "agent"
AGENT_DESCRIPTION = "An AgenticAI based online app for tracking family expenses, analyzing spending patterns, and generating reports to encourage financial discipline."
AGENT_MODEL = "gemini-flash-lite-latest"

# DB Details
DB_NAME = "family_expenses.db"
TABLE_NAME = "expenses"
import os
DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite+aiosqlite:///./{DB_NAME}")