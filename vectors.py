
import math

from term_stats import fmt, matrix_table


def tf_idf(wtf, idf):
    return {
        t: {
            d: w * idf[t] for d, w in row.items()
           } 
    for t, row in wtf.items()}


def doc_lengths(tfidf, docs):
    squares ={
              d: 0.0 for d in docs
             }
    for row in tfidf.values():
        for d, v in row.items():
            squares[d] += v * v
    return  {
        d: math.sqrt(s) for d, s in squares.items()
            }


def normalize(tfidf, lengths):
    return {
        t: {
            d: (v / lengths[d] if lengths[d]else 0.0) 
               for d, v in row.items()
           }
            for t, row in tfidf.items()
          }



def tfidf_table(tfidf, docs):
    return matrix_table(tfidf, docs)


def lengths_table(lengths):
    return ["doc", "length"], [[f"d{d}", fmt(lengths[d])] for d in sorted(lengths)]


def normalized_table(normalized, docs):
    return matrix_table(normalized, docs)
