from typing import TypedDict


class ResearchState(TypedDict, total=False):
    """
    Shared LangGraph state.

    Every node reads from this state and returns updates to this state.
    """
    topic: str
    max_results: int
    use_pdf_text: bool

    search_query: str
    papers: list[dict]
    critic_feedback: str
    comparison: str
    final_report: str

    retry_count: int
    errors: list[str]
