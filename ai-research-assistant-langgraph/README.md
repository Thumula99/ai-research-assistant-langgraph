# LangGraph AI Research Assistant for Computer Science Papers

This is a free-first multi-agent AI research assistant for students.

It uses **LangGraph** to orchestrate agents.

## What it does

User enters a topic such as:

```text
retrieval augmented generation evaluation
```

The app:

1. Plans a better arXiv search query
2. Searches arXiv papers
3. Summarizes papers with Gemini
4. Critiques the summaries
5. Compares the papers
6. Writes a final research report

## Agents

```text
Planner Agent
    ↓
Search Agent
    ↓
Summarizer Agent
    ↓
Critic Agent
    ↓
Comparison Agent
    ↓
Report Agent
```

## LangGraph workflow

The actual graph is in:

```text
graph/research_graph.py
```

The shared state is in:

```text
graph/research_state.py
```

The graph nodes are in:

```text
graph/research_nodes.py
```

## Tech stack

- Python
- Streamlit
- LangGraph
- Gemini API
- arXiv API
- PyMuPDF
- pandas

## Setup

### 1. Create virtual environment

```bash
python -m venv venv
```

### 2. Activate it

Windows:

```bash
venv\Scripts\activate
```

macOS / Linux:

```bash
source venv/bin/activate
```

### 3. Install packages

```bash
pip install -r requirements.txt
```

### 4. Create `.env`

Copy `.env.example` and rename it to `.env`.

Then add your Gemini API key:

```env
GEMINI_API_KEY=your_real_key_here
GEMINI_MODEL=gemini-3.5-flash
```

### 5. Run the app

```bash
streamlit run app.py
```

## Recommended first test

Use:

```text
retrieval augmented generation evaluation
```

Settings:

```text
Number of papers = 3
Use PDF text = off
```

## Why this is better than a normal chatbot

This project has a real agentic workflow:

- LangGraph shared state
- Multiple graph nodes
- Conditional fallback search
- Separate agents for planning, searching, summarizing, critiquing, comparing, and reporting
- Streamlit UI
- Downloadable report

## Next upgrades

After this works, add:

1. ChromaDB vector database
2. RAG follow-up question answering
3. LangGraph loop: if critic says "Weak", run summarizer again
4. PDF citation chunks
5. Evaluation with RAGAS or DeepEval
