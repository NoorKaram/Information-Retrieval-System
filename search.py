def clean(s):
    return s.replace('"', "").strip()


# Documents where the words appear next to each other, in order.
def phrase_docs(index, phrase):
    words = phrase.lower().split()
    if not words or any(w not in index for w in words):
        return set()
    common = set.intersection(*(set(index[w]) for w in words))
    hits = set() 
    for d in common:
        positions = [set(index[w][d]) for w in words]
        if any(all(p + k in positions[k] for k in range(1, len(words)))
               for p in index[words[0]][d]):
            hits.add(d)
    return hits


# Returns (sorted matching docs, query terms used for scoring).
def boolean_search(index, q):
    q = q.strip()
    if " AND NOT " in q:
        a, b = q.split(" AND NOT ", 1)
        a, b = clean(a), clean(b)
        docs = phrase_docs(index, a) - phrase_docs(index, b)
        qterms = a.lower().split()

    elif " AND " in q:
        parts = [clean(p) for p in q.split(" AND ")]
        docs = set.intersection(*(phrase_docs(index, p) for p in parts))
        qterms = [t for p in parts for t in p.lower().split()]

    else:
        p = clean(q)
        docs = phrase_docs(index, p)
        qterms = p.lower().split()
    return sorted(docs), qterms


# {doc: [start positions]} for every document where the phrase matches.
def phrase_positions(index, phrase):
    words = phrase.lower().split()
    if not words or any(w not in index for w in words):
        return {}
    common = set.intersection(*(set(index[w]) for w in words))
    result = {}
    for d in sorted(common):
        positions = [set(index[w][d]) for w in words]
        starts = [p for p in sorted(index[words[0]][d])
                  if all(p + k in positions[k] for k in range(1, len(words)))]
        if starts:
            result[d] = starts
    return result



