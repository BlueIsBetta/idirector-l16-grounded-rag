"""Local retrieval over exact-span chunks. No network. Creator: Billy Fouts."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from index.build_index import build_index, tokenize

def retrieve(query, index=None, k=3):
    index = index or build_index()
    terms = tokenize(query)
    scored = []
    for chunk in index["chunks"]:
        score = sum(index["idf"].get(t, 0) for t in terms if t in chunk["tokens"])
        overlap = sum(1 for t in terms if t in chunk["tokens"])
        if score:
            scored.append({**chunk, "score": score, "overlap": overlap})
    scored.sort(key=lambda c: (-c["score"], c["doc_id"], c["start"]))
    return scored[:k]
