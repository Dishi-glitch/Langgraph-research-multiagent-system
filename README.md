# LangGraph Multi-Agent Research Assistant (Corrected)

This project creates a research report through the following workflow:

1. Generate analyst personas for the topic.
2. Pause for human review; revise personas if feedback is provided.
3. Launch interviews in parallel with LangGraph's `Send` API.
4. Each interview loops through analyst questions, a single Tavily search, and context-grounded expert answers.
5. Save the interview and write a section for each analyst.
6. Generate the overall report, introduction, and conclusion in parallel.
7. Merge the final report.

## Important graph entry point

LangGraph Studio's full workflow is the `deep_agent` graph in `src/deep_agent.py`. The config also exposes the small analyst approval graph and interview subgraph for debugging.

## Setup (Windows PowerShell)

Use Python 3.12 or 3.13 and install `uv` if needed:

```powershell
python --version
pip install uv
```

From this project directory:

```powershell
uv sync
Copy-Item .env.example .env
```

Open `.env` locally and add your own `GOOGLE_API_KEY` and `TAVILY_API_KEY`. **Do not paste these secrets into chat or commit the `.env` file.**

Run LangGraph Studio/local API:

```powershell
uv run langgraph dev
```

If the CLI asks which graph to open, select `deep_agent` for the complete research workflow. The `create_analysts` graph is only the analyst-creation/review loop; `interview` is the interview subgraph.

## Corrections made

- Studio config exposes the full graph as `deep_agent` and correctly points to `src/deep_agent.py:graph`.
- Removed the duplicate web-search branch from the interview graph so one question produces one search-context result.
- Kept the tutorial's analyst-review interrupt inside `human_feedback`; removed the redundant compile-time interrupt-before pause from the small graph.
- Removed the invalid/unused `human_feedback_update` schema-indexing function.
- Removed duplicate `save_interview` definition and duplicate search-node implementation from `nodes.py`.
- Made the search-query Pydantic field required.
- Improved interview routing checks and final-report heading/source handling.
- Passed retrieved context and interview transcript into section writing.
- Added `context: []` and the turn limit in `Send` payloads so interview state has explicit initial values.

## Notes

- The project code was syntax-checked, but it was not executed against Gemini/Tavily credentials or live API calls in this environment.
- Model availability, API quotas, and credentials are account/provider-side; the model string in `models.py` is retained from your pasted project.
