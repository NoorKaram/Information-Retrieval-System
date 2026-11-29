"""
MEMBER 1 - Part A: Spark positional index + dataset loading.

Reads d1.txt, d2.txt, ... from a dataset folder and builds
    index = {term: {doc_id: [positions]}}      (positions are 1-based)
Terms are lowercased and split on whitespace.

Run alone:  python positional_index.py [dataset_folder]
Needs:      pip install pyspark   (and Java)
"""
import os
import re
import sys
from pathlib import Path

DEFAULT_DIR = Path(__file__).parent / "dataset"


def load_docs(folder=DEFAULT_DIR):
    """Returns {doc_id: text} for every d<number>.txt file in the folder."""
    folder = Path(folder)
    texts = {}
    for p in folder.glob("*.txt"):
        m = re.fullmatch(r"d(\d+)", p.stem, re.I)
        if m:
            texts[int(m.group(1))] = p.read_text(encoding="utf-8-sig")
    if not texts:
        sys.exit(f"No d1.txt, d2.txt, ... files found in: {folder.resolve()}")
    return texts


def build_index(texts):
    """Spark job. Returns {term: {doc_id: [positions]}}."""
    os.environ["PYSPARK_PYTHON"] = sys.executable
    from pyspark.sql import SparkSession

    spark = SparkSession.builder.master("local[*]").appName("PosIndex").getOrCreate()
    sc = spark.sparkContext
    sc.setLogLevel("ERROR")

    def postings(item):
        d, text = item
        return [((t, d), i + 1) for i, t in enumerate(text.lower().split())]

    rdd = (sc.parallelize(list(texts.items()))
           .flatMap(postings)
           .groupByKey()
           .map(lambda kv: (kv[0][0], (kv[0][1], sorted(kv[1]))))
           .groupByKey()
           .map(lambda kv: (kv[0], dict(kv[1]))))
    index = dict(rdd.collect())
    spark.stop()
    return index


def index_table(index):
    """Table for display: (header, rows)."""
    rows = [[t, len(index[t]), "     ".join(f"d{d}: {index[t][d]}" for d in sorted(index[t]))]
            for t in sorted(index)]
    return ["term", "df", "document : positions"], rows


if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_DIR
    idx = build_index(load_docs(folder))
    for term in sorted(idx):
        print(term, "->", "; ".join(f"d{d}: {p}" for d, p in sorted(idx[term].items())))
