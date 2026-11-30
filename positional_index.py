import os
import sys
from pathlib import Path

DEFAULT_DIR = Path(__file__).parent / "dataset"


def load_docs(folder=DEFAULT_DIR):
    """Returns {internal_doc_id: text} for every .txt file in folder."""
    folder = Path(folder)

    if not folder.is_dir():
        raise FileNotFoundError(
            f"Dataset folder does not exist: {folder.resolve()}"
        )

    files = sorted(folder.glob("*.txt"), key=lambda p: int(p.stem[1:]))

    if not files:
        raise FileNotFoundError(
            f"No .txt documents found in: {folder.resolve()}"
        )

    return {
        doc_id: path.read_text(encoding="utf-8-sig")
        for doc_id, path in enumerate(files, start=1)
    }

def build_index(texts):
    """Spark job. Returns {term: {doc_id: [positions]}}."""
    os.environ["PYSPARK_PYTHON"] = sys.executable
    from pyspark.sql import SparkSession

    spark = SparkSession.builder.master("local[*]").appName("PosIndex").getOrCreate()
    sc = spark.sparkContext
    sc.setLogLevel("ERROR")

    def postings(item):
        doc_id, text = item
        return [
            ((term, doc_id), pos + 1)
            for pos, term in enumerate(text.lower().split())
        ]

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
    rows = [[t,"     ".join(f"d{d}: {index[t][d]}" for d in sorted(index[t]))]
            for t in sorted(index)]
    return ["term",  "document : positions"], rows


if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_DIR
    idx = build_index(load_docs(folder))
    for term in sorted(idx):
        print(term, "->", "; ".join(f"d{d}: {p}" for d, p in sorted(idx[term].items())))
