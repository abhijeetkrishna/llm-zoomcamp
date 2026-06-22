# Module 1 Homework — Agentic RAG

Solution to [homework.md](homework.md). The knowledge base is the course
lessons themselves, pulled from the repo at commit `8c1834d`.

## Setup

```bash
uv sync
```

The OpenAI key is read from the repo-root `.env` (`OPENAI_API_KEY`) via
`python-dotenv` (`load_dotenv()` walks up to find it).

## Run

```bash
uv run jupyter notebook homework1.ipynb
```

## Files

- [ingest.py](ingest.py) — load lessons from GitHub (`gitsource`), build the
  minsearch index, chunk pages
- [rag_helper.py](rag_helper.py) — `RAG` class adapted to the `filename`/`content`
  schema; `llm` returns the whole response and `rag` returns answer + token
  usage (`RAGResult`)
- [agent.py](agent.py) — the `search` tool + agent instructions for Q6
- [homework1.ipynb](homework1.ipynb) — walks through Q1–Q6

## Answers

| Question | Answer |
|---|---|
| Q1. Lesson pages | **72** |
| Q2. First result filename | **`01-agentic-rag/lessons/14-agentic-loop.md`** |
| Q3. Input tokens (RAG over pages) | **~7000** (7130) |
| Q4. Number of chunks (`size=2000`, `step=1000`) | **295** |
| Q5. Fewer input tokens with chunking | **3× fewer** (7130 → 2313) |
| Q6. Agent `search` calls | **4** |

Model: OpenAI `gpt-5.4-mini`. Q3/Q5/Q6 are LLM-dependent — closest option counts.
