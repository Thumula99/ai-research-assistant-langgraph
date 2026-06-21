from services.gemini_service import generate_text


def critique_summaries(papers: list[dict]) -> str:
    """
    Critic Agent:
    Reviews whether the paper summaries are useful enough.

    In this starter version, the critic gives feedback for the final report.
    Later, you can use this feedback to automatically loop back and improve weak summaries.
    """
    notes = []

    for index, paper in enumerate(papers, start=1):
        notes.append(
            f"""
Paper {index}: {paper.get("title")}
Summary:
{paper.get("ai_summary", "")}
"""
        )

    prompt = f"""
You are a strict research quality critic.

Review these AI-generated paper summaries.

{chr(10).join(notes)}

Return:
1. Overall quality: Good / Medium / Weak
2. Missing information
3. Suggestions to improve the final report
4. Any warning about unsupported claims
"""

    return generate_text(prompt, temperature=0.1)
