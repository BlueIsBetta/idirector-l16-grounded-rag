# Grounded RAG With Exact Citations

Creator: Billy Fouts. Built by iDIRECTOR, Ladder Level 16.

Retrieval-augmented assistant over a rights-clean local corpus. Every
answer cites exact source spans with character offsets. Unsupported
questions abstain. No network.

Run:
1. `python3 index/build_index.py` — build local index from manifest.
2. `python3 answer.py "When does the workshop open?"`
3. `python3 eval_rag.py` — recall, citation, abstention metrics JSON.
4. `python3 test_rag.py` — PASS lines ending ALL TESTS RAN CLEAN.

Files: README.md, corpus/manifest.json, corpus/docs/guide.md,
index/build_index.py, retrieve.py, answer.py, citations.py,
eval_rag.py, test_rag.py.

## Proof — L16 100%

- Creator: Billy Fouts
- iDIRECTOR Ladder Level 16: Grounded RAG — **L16 100%**
- App: https://blueisbetta.github.io/idirector/ — Licensed · Studio & Command, Brain Active · NVIDIA, no price shown
- iDIRECTOR source commit: `2fdade4` ("L16 grounded RAG") on https://github.com/BlueIsBetta/idirector (main)
- Run date: 2026-12-12 (America/Chicago)
- Seats: Maya (plan spec) APPROVED / RAN CLEAN; Finn (build) APPROVED / RAN CLEAN; Devon (QA) APPROVED / RAN CLEAN; Operator approved on evidence; Decisions 0
- Provider receipt (Finn): nvidia · nvidia/nemotron-3.5-lightning-30b-a3b · fallback: no · 17915ms · 2183 chars · 2026-12-12T17:21:06.205Z
- Verdict: APPROVED by Operator (all checks passed) — Improve: nothing — every check passed.
- Tests: `test_rag.py` PASS lines + `ALL TESTS RAN CLEAN`; recall_at_3 = 1.0, citation_exact_match = 1.0, abstention = 1.0, network = none (100%)
- Bundle: grounded-rag · python · entry: answer.py · exactly nine files
- Bundle digest: `cc8e55fc5cd50f60d43cddfa16140fc79383570b5d939813aea087adae7fc139`

### Artifact manifest (Finn, as delivered)

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| README.md | 686 | d6cf520acb3b11bd75a3715e840cecdbbb16aedd106cd5d232ab258e5dc0d87f |
| answer.py | 1084 | dacc090c7f76c6176193c1fb16da08604d5cc6386ccd75fc753bc63897ac4823 |
| citations.py | 480 | 8d9239b183cf133e325363b3371db77f077ef4060a360e274feef97a993f9a84 |
| corpus/docs/guide.md | 450 | a837494d4b99c5f9a644ee6c19201c3891e9a5bcad0c0c7a850ed1ce2b0dd006 |
| corpus/manifest.json | 167 | 629a8291d2a115ecf1cbcbf81130c6038934f54f4d78a8009c7db45dcec5cf7a |
| eval_rag.py | 1718 | e9d1f5329c9a1f0e3a49ec05035ee81145e1913d88dd78009d04dffba5915378 |
| index/build_index.py | 2195 | 3a2f2d3f2c86cc7eaaf93436be5252dfd03419f86bf4360dd32e84b86cbddaae |
| retrieve.py | 707 | f1c9e5da837f1e34f9df70e27570324076eee5f5e355a39c5f8b55c7f2b61cef |
| test_rag.py | 2184 | ed7f6215f12a1927586b31378ab0d1e4ae32438dde3dc28e1855a1351ea5e018 |

Note: this README adds this proof section to the delivered README.md (686 bytes, hash above); the other eight artifact files are published as delivered.
