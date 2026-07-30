from langgraph.graph import StateGraph, START, END

from state import State
from parser import parse_permits
from scorer import score_permits
from enricher import enrich_permits

builder = StateGraph(State)
builder.add_node("parse_permits", parse_permits)
builder.add_node("score_permits", score_permits)
builder.add_node("enrich_permits", enrich_permits)
builder.add_edge(START, "parse_permits")
builder.add_edge("parse_permits", "score_permits")
builder.add_edge("score_permits", "enrich_permits")
builder.add_edge("enrich_permits", END)
graph = builder.compile()

if __name__ == "__main__":
    with open("fixtures/vancouver_permits.json") as f:
        raw = f.read()
    result = graph.invoke(State(raw_data=raw))
    print(f"rows: {len(result['rows'])}")
    print(f"errors: {len(result['errors'])}")
    print(result["rows"][1])