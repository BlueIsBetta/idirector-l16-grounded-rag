"""Real grounded-RAG tests. Creator: Billy Fouts."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from index.build_index import build_index
from retrieve import retrieve
from answer import answer_question, ABSTAIN
from citations import verify_citation
from eval_rag import evaluate

failures = 0
def check(name, cond):
    global failures
    print(("PASS " if cond else "FAIL ") + name)
    failures += 0 if cond else 1

def main():
    index = build_index()
    check("rights-clean corpus manifest",
          bool(index["source"]) and bool(index["license"]) and len(index["chunks"]) >= 8)
    check("exact citation spans offsets",
          all(index["documents"][c["doc_id"]][c["start"]:c["end"]] == c["text"]
              for c in index["chunks"]))
    hits = retrieve("When does the workshop open?", index=index, k=3)
    check("retrieval recall measured", bool(hits) and "sunrise" in hits[0]["text"])
    result = answer_question("What color is the harbor lighthouse?", index=index)
    check("grounded answer cites exact source",
          not result["abstained"] and "red and white" in result["answer"]
          and verify_citation(result["citations"][0], index["documents"]))
    unsupported = answer_question("What is the stock price of the Mars colony?", index=index)
    check("unsupported questions abstain",
          unsupported["abstained"] and unsupported["answer"] == ABSTAIN
          and unsupported["citations"] == [])
    forged = dict(result["citations"][0], quote="fabricated quote")
    check("fabricated citation denied", not verify_citation(forged, index["documents"]))
    metrics = evaluate()
    check("recall citation abstention metrics measured",
          metrics["recall_at_3"] == 1.0 and metrics["citation_exact_match"] == 1.0
          and metrics["abstention"] == 1.0 and metrics["network"] == "none")
    again = answer_question("What color is the harbor lighthouse?", index=index)
    check("deterministic rerun no network", again == result)
    print("ALL TESTS RAN CLEAN" if failures == 0 else "TESTS FAILED")
    raise SystemExit(1 if failures else 0)

if __name__ == "__main__":
    main()
