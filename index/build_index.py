"""Build a local grounded-RAG index. No network. Creator: Billy Fouts."""
import json, math, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TITLE = "Grounded RAG With Exact Citations"
STOP = {"the","a","an","is","are","does","do","what","when","where","who","how","on","in","at","of","to","for"}

def _stem(token):
    if token.endswith("ies") and len(token) > 4:
        return token[:-3] + "y"
    if token.endswith("es") and len(token) > 4:
        return token[:-2]
    if token.endswith("s") and len(token) > 3:
        return token[:-1]
    return token

def tokenize(text):
    return [_stem(t) for t in re.findall(r"[a-z0-9]+", str(text).lower()) if t not in STOP]

def load_corpus(root=ROOT):
    root = Path(root)
    manifest = json.loads((root / "corpus/manifest.json").read_text(encoding="utf-8"))
    docs = {}
    for item in manifest["documents"]:
        docs[item["id"]] = (root / item["path"]).read_text(encoding="utf-8")
    return manifest, docs

def build_index(root=ROOT):
    manifest, docs = load_corpus(root)
    chunks = []
    for doc_id, text in docs.items():
        for match in re.finditer(r"[^.!?\n]+[.!?]", text):
            span = match.group(0).strip()
            if len(span) < 12 or span.startswith("#"):
                continue
            start = text.index(span, match.start())
            chunks.append({"doc_id": doc_id, "start": start,
                           "end": start + len(span), "text": span,
                           "tokens": tokenize(span)})
    df = {}
    for chunk in chunks:
        for token in set(chunk["tokens"]):
            df[token] = df.get(token, 0) + 1
    n = max(len(chunks), 1)
    idf = {t: math.log(1 + n / (1 + c)) + 1 for t, c in df.items()}
    return {"source": manifest["source"], "license": manifest["license"],
            "documents": docs, "chunks": chunks, "idf": idf}

if __name__ == "__main__":
    index = build_index()
    out = ROOT / "index/index.json"
    out.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"chunks": len(index["chunks"]),
                      "source": index["source"], "license": index["license"]}, indent=2))
