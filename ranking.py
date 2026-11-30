"""
MEMBER 5 - Query vector, cosine similarity and ranking.

The query is weighted like a document: (1 + log10(TF)) * IDF, then L2-normalized.
Similarity = dot product of the normalized query vector and a normalized doc vector.
"""
import math

from term_stats import weight


def query_vector(qterms, idf):
    counts = {}
    for t in qterms:
        if t in idf:
            counts[t] = counts.get(t, 0) + 1
    vec = {t: weight(c) * idf[t] for t, c in counts.items()}
    length = math.sqrt(sum(v * v for v in vec.values()))
    return {t: (v / length if length else 0.0) for t, v in vec.items()}


def rank(docs, qterms, idf, normalized):
    """Returns [(doc, score)] sorted from highest to lowest similarity."""
    q = query_vector(qterms, idf)
    scores = {d: sum(w * normalized[t].get(d, 0.0) for t, w in q.items()) for d in docs}
    return sorted(scores.items(), key=lambda x: (-x[1], x[0]))


def results_table(ranked):
    return (["Rank", "Document", "Similarity"],
            [[i, f"d{d}", f"{s:.4f}"] for i, (d, s) in enumerate(ranked, 1)])


def query_table(qterms, idf):
    """Query-vector rows: term, weighted TF, query TF-IDF, normalized weight. Also the length."""
    counts = {}
    for t in qterms:
        if t in idf:
            counts[t] = counts.get(t, 0) + 1
    vec = {t: weight(c) * idf[t] for t, c in counts.items()}
    length = math.sqrt(sum(v * v for v in vec.values()))
    rows = [[t, f"{weight(counts[t]):.4f}", f"{vec[t]:.4f}",
             f"{(vec[t] / length if length else 0.0):.4f}"] for t in vec]
    return length, rows
