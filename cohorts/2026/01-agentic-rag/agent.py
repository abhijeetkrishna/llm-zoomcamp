"""Agent pieces for Q6: a `search` tool over the chunk index.

We give the LLM a `search` tool and let it decide when (and what) to search.
The tool is a typed, documented function so frameworks like toyaikit can derive
the JSON schema automatically from the type hint and docstring.
"""

AGENT_INSTRUCTIONS = """
You're a course teaching assistant. Answer the student's question using the
search tool. Make multiple searches with different keywords before answering.
""".strip()


def make_search(index, num_results=5):
    """Build a `search` tool bound to a specific index.

    Returns a typed, documented function so an agent framework can read its
    type hint and docstring to build the tool schema.
    """

    def search(query: str) -> list[dict]:
        """
        Search the course lessons for entries matching the given query.
        """
        return index.search(query, num_results=num_results)

    return search
