"""Measured RAG evaluation: recall, citations, abstention. Creator: Billy Fouts."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from index.build_index import build_index
from retrieve import retrieve
from answer import answer_question
from citations import verify_citation

CASES = [
    ("When does the workshop open?", "sunrise"),
    ("What color is the harbor lighthouse?", "red and white"),
    ("When do garden volunteers water tomatoes?", "Tuesday"),
    ("How long does the library lend brass telescopes?", "seven nights"),
    ("What do kitchen classes teach on Saturday?", "sourdough"),
]
UNSUPPORTED = [
    "What is the stock price of the Mars colony?",
    "Who won the chess championship in Atlantis?",
    "How many moons orbit the purple planet?",
]

def evaluate():
    index = build_index()
    recalled = cited = answered = 0
    for query, expected in CASES:
        hits = retrieve(query, index=index, k=3)
        recalled += any(expected.lower() in h["text"].lower() for h in hits)
        result = answer_question(query, index=index)
        answered += not result["abstained"]
        cited += bool(result["citations"]) and all(
            verify_citation(c, index["documents"]) for c in result["citations"])
    abstained = sum(answer_question(q, index=index)["abstained"] for q in UNSUPPORTED)
    return {"cases": len(CASES), "recall_at_3": recalled / len(CASES),
            "citation_exact_match": cited / len(CASES),
            "answered": answered, "abstention": abstained / len(UNSUPPORTED),
            "unsupported": len(UNSUPPORTED), "network": "none"}

if __name__ == "__main__":
    print(json.dumps(evaluate(), indent=2))
