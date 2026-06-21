import streamlit as st
import pandas as pd

from config import APP_NAME, GEMINI_API_KEY
from pipeline.research_pipeline import run_research_pipeline


st.set_page_config(
    page_title=APP_NAME,
    page_icon="🧠",
    layout="wide",
)

st.title("🧠 LangGraph AI Research Assistant")
st.write(
    "A free-first multi-agent research assistant using LangGraph, arXiv, and Gemini."
)

with st.sidebar:
    st.header("Settings")

    max_results = st.slider(
        "Number of papers",
        min_value=1,
        max_value=5,
        value=3,
        help="Start with 3 to reduce Gemini API usage.",
    )

    use_pdf_text = st.checkbox(
        "Use PDF text instead of only abstracts",
        value=False,
        help="Better summaries, but slower and uses more tokens.",
    )

    st.markdown("---")
    st.caption("Agents: Planner → Search → Summarizer → Critic → Comparer → Reporter")

if not GEMINI_API_KEY:
    st.warning(
        "GEMINI_API_KEY is missing. Create a .env file using .env.example."
    )

topic = st.text_input(
    "Enter a research topic",
    placeholder="Example: retrieval augmented generation evaluation",
)

run_button = st.button("Run LangGraph Research Assistant", type="primary")

if run_button:
    if not topic.strip():
        st.error("Please enter a research topic.")
        st.stop()

    if not GEMINI_API_KEY:
        st.error("Please add GEMINI_API_KEY to your .env file first.")
        st.stop()

    status_box = st.empty()

    def show_progress(message: str):
        status_box.info(message)

    try:
        result = run_research_pipeline(
            user_topic=topic,
            max_results=max_results,
            use_pdf_text=use_pdf_text,
            progress_callback=show_progress,
        )

        status_box.success("LangGraph workflow completed.")

        st.subheader("LangGraph Workflow")
        st.code(
            "START → planner → search → summarize → critic → compare → report → END",
            language="text",
        )

        st.subheader("Search Query Used")
        st.code(result.get("search_query", ""))

        papers = result.get("papers", [])

        if papers:
            st.subheader("Papers Found")

            paper_table = pd.DataFrame(
                [
                    {
                        "Title": paper["title"],
                        "Published": paper["published"],
                        "Authors": ", ".join(paper["authors"][:3]),
                        "URL": paper["abs_url"],
                    }
                    for paper in papers
                ]
            )

            st.dataframe(paper_table, use_container_width=True)

            st.subheader("AI Summaries")

            for index, paper in enumerate(papers, start=1):
                with st.expander(f"{index}. {paper['title']}"):
                    st.write(f"**Published:** {paper['published']}")
                    st.write(f"**Authors:** {', '.join(paper['authors'])}")
                    st.write(f"**Paper URL:** {paper['abs_url']}")
                    if paper.get("pdf_error"):
                        st.warning(f"PDF read failed: {paper['pdf_error']}")
                    st.markdown(paper.get("ai_summary", ""))

            st.subheader("Critic Feedback")
            st.markdown(result.get("critic_feedback", ""))

            st.subheader("Comparison")
            st.markdown(result.get("comparison", ""))

        st.subheader("Final Research Report")
        st.markdown(result.get("final_report", ""))

        st.download_button(
            label="Download Report as Markdown",
            data=result.get("final_report", ""),
            file_name="research_report.md",
            mime="text/markdown",
        )

        errors = result.get("errors", [])
        if errors:
            st.subheader("Errors / Warnings")
            for error in errors:
                st.warning(error)

    except Exception as error:
        st.error("Something went wrong.")
        st.exception(error)
