from langchain_community.utilities import SQLDatabase
from dataclasses import dataclass
from langchain_core.tools import tool

from libs.langchain.tests.unit_tests.agents.test_chat import get_action_and_input
db = SQLDatabase.from_uri("sqlite:///learn-way.db")

@dataclass
class RuntimeContext:
    db: SQLDatabase

@tool
def execute_sql(query: str) -> str:
    """Execute a SQL query against the database."""
    runtime = get_runtime()
    result = db.run(query)
    return str(result)
