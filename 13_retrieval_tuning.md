# Retrieval Tuning Notes

## Query: "What is AI?"

---

## Top-K = 1

Result:

* Artificial Intelligence is the simulation of human intelligence.

Observation:

* Very precise
* May miss additional context

---

## Top-K = 2

Result:

* AI definition
* Machine learning explanation

Observation:

* Balanced result
* Good context coverage

---

## Top-K = 3

Result:

* AI definition
* ML explanation
* Deep learning info

Observation:

* More context
* Slight noise introduced

---

## Top-K = 5

Result:

* Includes unrelated topics (FastAPI, SQL)

Observation:

* Too much noise
* Reduces answer quality

---

## Key Learnings

* Small K improves precision
* Large K improves recall but adds noise
* Optimal K depends on use case

---

## Additional Tuning

### Metadata Filtering

Filter documents by:

* source
* tags
* date

Improves retrieval accuracy

---

### Query Rewriting

Rewrite vague queries into:

* More descriptive
* More structured

---

### Hybrid Search

Combine:

* Keyword search (exact match)
* Vector search (semantic)

---

## Final Insight

Retrieval quality is the most important factor in RAG performance. Before changing the model, always tune retrieval parameters.
