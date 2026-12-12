"""Grounded extractive answers with abstention. Creator: Billy Fouts."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from index.build_index import build_index, tokenize
from retrieve import retrieve
from citations import make_citation, verify_citation, format_citation

ABSTAIN = "I don't know from the local corpus."

def answer_question(query, index=None):
    index = index or build_index()
    terms = set(tokenize(query))
    hits = retrieve(query, index=index, k=3)
    if not hits or hits[0]["overlap"] < min(2, len(terms)):
        return {"answer": ABSTAIN, "abstained": True, "citations": []}
    hit = hits[0]
    citation = make_citation(hit)
    assert verify_citation(citation, index["documents"])
    return {"answer": hit["text"], "abstained": False,
            "citations": [citation],
            "formatted": hit["text"] + " " + format_citation(citation)}

if __name__ == "__main__":
    query = " ".join(sys.argv[1:]) or "When does the workshop open?"
    print(json.dumps(answer_question(query), indent=2))
