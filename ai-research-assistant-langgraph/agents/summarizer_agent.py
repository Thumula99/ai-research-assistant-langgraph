from services.gemini_service import generate_text


def summarize_paper(paper: dict, pdf_text: str = "") -> str:
    """
    Summarizer Agent:
    Summarizes one paper using PDF text if available, otherwise the abstract.
    """
    source_text = pdf_text if len(pdf_text) > 800 else paper.get("summary", "")

    prompt = f"""
You are a computer science research assistant.

Summarize the paper below for a 2nd-year IT undergraduate.

Paper title:
{paper.get("title")}

Authors:
{", ".join(paper.get("authors", []))}

Published:
{paper.get("published")}

Paper text or abstract:
{source_text[:12000]}

Return in this exact format:

### Problem
What problem does the paper solve?

### Method
What method, architecture, algorithm, or approach does it use?

### Dataset / Evaluation
What dataset, benchmark, or evaluation method is mentioned? If not clear, say "Not clearly mentioned in the provided text."

### Key Contribution
What is the most important contribution?

### Limitation
What is one limitation or weakness?

### Simple Explanation
Explain the paper in simple student-friendly language.
"""

    return generate_text(prompt, temperature=0.2)
