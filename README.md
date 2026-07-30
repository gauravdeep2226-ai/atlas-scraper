# Atlas Scraper

A Canada permit-data pipeline built with **Python + LangGraph**.
Ingests raw municipal building-permit data, structures it into typed rows, and derives lead signals.

**Status:** Learning project — in active development.

---

## What it does

Takes messy government permit JSON and runs it through a multi-node pipeline:

1. **Parse** — reads raw permit data, validates each record into a typed `PermitRow` (address, type, dates, value, applicant, etc.). Bad records are logged, not dropped silently.
2. **Score** — derives `status` (issued / pending) and `age_days` (how old the permit is) from the dates.
3. **Enrich** — derives `freshness` (hot / warm / cold) so leads can be ranked by recency.

Each stage is a separate node passing one shared, typed state object down the line.

---

## Architecture

```
raw JSON → [parse] → [score] → [enrich] → structured, scored rows
             node 1    node 2    node 3
```

- **state.py** — the typed schema: `PermitRow` (one permit) + `State` (the shared object passed between nodes).
- **parser.py** — node 1: raw data → typed rows.
- **scorer.py** — node 2: derives status + age.
- **enricher.py** — node 3: derives freshness.
- **graph.py** — wires the nodes into a LangGraph pipeline and runs it.
- **fixtures/** — saved permit data for deterministic testing (incl. an edge-case fixture that tests both issued and pending paths).

---

## Stack

- Python 3.14
- [LangGraph](https://github.com/langchain-ai/langgraph) — multi-node orchestration
- Pydantic — typed state + validation

---

## Engineering principles

Built foolproof from day 1:

- Pinned dependency versions (`requirements.txt`)
- Typed state — wrong data fails at the node, not three nodes later
- Structured logging in every node
- Explicit per-record error handling (one bad record never kills the run)
- Isolated virtual environment
- Fixture-based testing before any live scraping

---

## Roadmap

- [x] Multi-node LangGraph pipeline (parse → score → enrich)
- [x] Typed state + validation
- [x] Edge-case testing (issued vs pending)
- [ ] RAG layer — query permits by meaning, not exact match
- [ ] Live scraping (multiple cities)
- [ ] Deployment

---

## Run it

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python graph.py
```
