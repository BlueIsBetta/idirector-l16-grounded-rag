"""Exact citation spans and verification. Creator: Billy Fouts."""

def make_citation(chunk):
    return {"doc_id": chunk["doc_id"], "start": chunk["start"],
            "end": chunk["end"], "quote": chunk["text"]}

def verify_citation(citation, documents):
    text = documents.get(citation["doc_id"], "")
    return text[citation["start"]:citation["end"]] == citation["quote"]

def format_citation(citation):
    return "[{doc_id}:{start}-{end}] \"{quote}\"".format(**citation)
