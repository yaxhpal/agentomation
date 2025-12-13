from datetime import datetime, timezone

from langchain_tavily import TavilySearch


def get_current_time(**kwargs) -> dict:
    """Fetch current time."""
    return {
        "role": "tool",
        "name": "get_current_time",
        "description": "Fetch current time.",
        "content": datetime.now(timezone.utc).isoformat()
    }


tools = [TavilySearch(max_results=1, topic="general",), get_current_time]
