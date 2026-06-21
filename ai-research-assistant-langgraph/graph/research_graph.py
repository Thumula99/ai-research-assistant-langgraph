from langgraph.graph import StateGraph, START, END

from graph.research_state import ResearchState
from graph.research_nodes import (
    planner_node,
    search_node,
    fallback_search_node,
    summarize_node,
    critic_node,
    compare_node,
    report_node,
    no_results_report_node,
)


def route_after_search(state: ResearchState) -> str:
    """
    Conditional edge:
    Decide what to do after search.
    """
    papers = state.get("papers", [])
    retry_count = state.get("retry_count", 0)

    if papers:
        return "summarize"

    if retry_count < 1:
        return "fallback_search"

    return "no_results_report"


def create_research_graph():
    """
    Builds and compiles the LangGraph research workflow.

    Graph:
    START
      -> planner
      -> search
      -> conditional:
            papers found     -> summarize
            no papers first  -> fallback_search
            no papers again  -> no_results_report
      -> critic
      -> compare
      -> report
      -> END
    """
    graph_builder = StateGraph(ResearchState)

    graph_builder.add_node("planner", planner_node)
    graph_builder.add_node("search", search_node)
    graph_builder.add_node("fallback_search", fallback_search_node)
    graph_builder.add_node("summarize", summarize_node)
    graph_builder.add_node("critic", critic_node)
    graph_builder.add_node("compare", compare_node)
    graph_builder.add_node("report", report_node)
    graph_builder.add_node("no_results_report", no_results_report_node)

    graph_builder.add_edge(START, "planner")
    graph_builder.add_edge("planner", "search")

    graph_builder.add_conditional_edges(
        "search",
        route_after_search,
        {
            "summarize": "summarize",
            "fallback_search": "fallback_search",
            "no_results_report": "no_results_report",
        },
    )

    graph_builder.add_conditional_edges(
        "fallback_search",
        route_after_search,
        {
            "summarize": "summarize",
            "fallback_search": "fallback_search",
            "no_results_report": "no_results_report",
        },
    )

    graph_builder.add_edge("summarize", "critic")
    graph_builder.add_edge("critic", "compare")
    graph_builder.add_edge("compare", "report")
    graph_builder.add_edge("report", END)
    graph_builder.add_edge("no_results_report", END)

    return graph_builder.compile()
