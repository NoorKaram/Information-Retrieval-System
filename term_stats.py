
import math


def weight(tf):
    return 1 + math.log10(tf) if tf > 0 else 0.0


def raw_tf(index):
    return {t: {d: len(p) for d, p in docs.items()} for t, docs in index.items()}


def weighted_tf(tf):
    return {t: {d: weight(c) for d, c in row.items()} for t, row in tf.items()}


def doc_freq(index):
    return {t: len(docs) for t, docs in index.items()}


def inverse_df(df, n):
    return {t: math.log10(n / c) for t, c in df.items()}


def fmt(x):
    return f"{x:.4f}" if x else "0"


def matrix_table(data, docs, f=fmt):
    head = ["term"] + [f"d{d}" for d in docs]
    rows = [[t] + [f(data[t].get(d, 0)) for d in docs] for t in sorted(data)]
    return head, rows


def tf_table(tf, docs):
    return matrix_table(tf, docs, str)


def weighted_tf_table(wtf, docs):
    return matrix_table(wtf, docs)


def df_idf_table(df, idf):
    return ["term", "df", "idf"], [[t, df[t], fmt(idf[t])] for t in sorted(df)]
