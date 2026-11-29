<<<<<<< HEAD
# IR Project: Positional Index & TF-IDF Search

An information retrieval system written in Python. A **PySpark** job builds a
positional index from a folder of text documents. The app then computes TF, DF/IDF,
TF-IDF and normalized document vectors, supports **phrase queries** and
**Boolean AND / AND NOT** queries, ranks the results by **cosine similarity**, and
shows everything in a simple **tkinter** GUI.

Course: Information Storage and Retrieval. Assigned domain: Healthcare.

## Features

- Positional index built with Spark (1-based token positions)
- Term frequency (raw and weighted), document frequency, IDF
- TF-IDF matrix, document vector lengths, normalized TF-IDF matrix
- Phrase queries using term positions, e.g. `"patient care"`
- Boolean queries: `AND` and `AND NOT` between phrases
- Ranking of the matching documents by cosine similarity
- Works on any dataset of `d1.txt, d2.txt, ...` files
- Clean light GUI with a table for every output

## Calculation conventions

| Item | Formula |
|---|---|
| Weighted TF | `1 + log10(TF)` for `TF > 0` |
| IDF | `log10(N / DF)` |
| TF-IDF | `Weighted TF x IDF` |
| Vector length | `sqrt(sum of squared TF-IDF weights)` |
| Normalized TF-IDF | `TF-IDF / vector length` |
| Similarity | dot product of the normalized query and document vectors |

Terms are lowercased and split on whitespace. Query terms use the same weighting
and are L2-normalized before the dot product.

## Project structure

```
=======
IR Project: Positional Index & TF-IDF Search

An information retrieval system written in Python. A PySpark job builds a positional index from a folder of text documents. The app then computes TF, DF/IDF, TF-IDF and normalized document vectors, supports phrase queries and Boolean AND / AND NOT queries, ranks the results by cosine similarity, and shows everything in a simple tkinter GUI.

Course: Information Storage and Retrieval. Assigned domain: Healthcare.

Features
Positional index built with Spark (1-based token positions)
Term frequency (raw and weighted), document frequency, IDF
TF-IDF matrix, document vector lengths, normalized TF-IDF matrix
Phrase queries using term positions, e.g. "patient care"
Boolean queries: AND and AND NOT between phrases
Ranking of the matching documents by cosine similarity
Works on any dataset of d1.txt, d2.txt, ... files
Clean light GUI with a table for every output
Calculation conventions
Item	Formula
Weighted TF	1 + log10(TF) for TF > 0
IDF	log10(N / DF)
TF-IDF	Weighted TF x IDF
Vector length	sqrt(sum of squared TF-IDF weights)
Normalized TF-IDF	TF-IDF / vector length
Similarity	dot product of the normalized query and document vectors

Terms are lowercased and split on whitespace. Query terms use the same weighting and are L2-normalized before the dot product.

Project structure
>>>>>>> 14c8f6675880f44afcb0b186b911d06d1902440c
project/
  app.py                 GUI, wiring, output.txt export
  positional_index.py    Dataset loading, Spark positional index
  term_stats.py          Raw TF, weighted TF, DF, IDF
  vectors.py             TF-IDF, vector lengths, normalized matrix
  search.py              Phrase queries, AND, AND NOT
  ranking.py             Query vector, similarity, ranking
  dataset/
    d1.txt ... d10.txt   The documents
<<<<<<< HEAD
```

## Requirements

| Tool | Version | Download |
|---|---|---|
| Python | 3.9 or newer | https://www.python.org/downloads/ |
| Java | 17 or newer | https://adoptium.net |
| PySpark | recent | `python -m pip install pyspark` |
| psutil (optional) | recent | `python -m pip install psutil` |

When installing Python on Windows, tick **Add python.exe to PATH** and keep the
**tcl/tk** option selected, since the GUI needs it.

Check what you already have:

```
=======
Requirements
Tool	Version	Download
Python	3.9 or newer	https://www.python.org/downloads/
Java	17 or newer	https://adoptium.net
PySpark	recent	python -m pip install pyspark
psutil (optional)	recent	python -m pip install psutil

When installing Python on Windows, tick Add python.exe to PATH and keep the tcl/tk option selected, since the GUI needs it.

Check what you already have:

>>>>>>> 14c8f6675880f44afcb0b186b911d06d1902440c
python --version
java -version
python -m pip show pyspark
python -c "import tkinter; print('tkinter ok')"
<<<<<<< HEAD
```

## Installation

```
git clone <repository-url>
cd <repository-folder>
python -m pip install pyspark psutil
```

## Run

```
python app.py
```

Wait 10 to 30 seconds. Spark starts first, then the window opens (it may appear
behind other windows).

## Usage

Type a query in the search box and press **Search** (or Enter). The **Results** tab
shows the matching documents, similarity scores and ranking. The other tabs show
the Positional Index, TF, Weighted TF, DF / IDF, TF-IDF, Doc Lengths and Normalized
tables.

Query examples (`AND` and `AND NOT` must be uppercase, quotes are optional):

```
=======
Installation
git clone <repository-url>
cd <repository-folder>
python -m pip install pyspark psutil
Run
python app.py

Wait 10 to 30 seconds. Spark starts first, then the window opens (it may appear behind other windows).

Usage

Type a query in the search box and press Search (or Enter). The Results tab shows the matching documents, similarity scores and ranking. The other tabs show the Positional Index, TF, Weighted TF, DF / IDF, TF-IDF, Doc Lengths and Normalized tables.

Query examples (AND and AND NOT must be uppercase, quotes are optional):

>>>>>>> 14c8f6675880f44afcb0b186b911d06d1902440c
"patient care"
"medical research"
"patient care AND medical research"
"patient care AND NOT medical research"
<<<<<<< HEAD
```

- **Phrase query:** the words must appear next to each other, in order.
- **AND:** documents that match both phrases.
- **AND NOT:** documents that match the first phrase but not the second.

## Using a different dataset

Replace the files inside the `dataset` folder, or point to another folder:

```
python app.py other_folder
```

The files must be named `d1.txt`, `d2.txt`, `d3.txt`, and so on (any number of
files), containing plain words separated by spaces with no punctuation.

Every run also writes the tables to `output.txt`.

## Team

| Member | File | Task |
|---|---|---|
| Noor | `positional_index.py` | Dataset loading, Spark positional index |
| Sara | `term_stats.py` | Raw TF, weighted TF, DF, IDF |
| Rodina | `vectors.py` | TF-IDF, vector lengths, normalized matrix |
| Asmaa | `search.py` | Phrase queries, AND, AND NOT |
| Manar | `ranking.py` | Query vector, similarity, ranking |
| Nourhan | `app.py` | GUI, wiring the modules, output export |

## Troubleshooting

| Message | Fix |
|---|---|
| `'python' is not recognized` | Reinstall Python with "Add to PATH" ticked, or try `py app.py` |
| Java error, or `JAVA_HOME` not set | Install Java 17+, then reopen the terminal |
| `No module named pyspark` | `python -m pip install pyspark` |
| `No d1.txt, d2.txt, ... files found` | Put the files in the `dataset` folder next to `app.py` |
| `No module named tkinter` | Reinstall Python with the tcl/tk option selected |
| Many `psutil` warnings | Harmless. `python -m pip install psutil` removes them |
=======
Phrase query: the words must appear next to each other, in order.
AND: documents that match both phrases.
AND NOT: documents that match the first phrase but not the second.
Using a different dataset

Replace the files inside the dataset folder, or point to another folder:

python app.py other_folder

The files must be named d1.txt, d2.txt, d3.txt, and so on (any number of files), containing plain words separated by spaces with no punctuation.

Every run also writes the tables to output.txt.

Team
Member	File	Task
Noor	positional_index.py	Dataset loading, Spark positional index
Sara	term_stats.py	Raw TF, weighted TF, DF, IDF
Rodina	vectors.py	TF-IDF, vector lengths, normalized matrix
Asmaa	search.py	Phrase queries, AND, AND NOT
Manar	ranking.py	Query vector, similarity, ranking
Nourhan	app.py	GUI, wiring the modules, output export
Troubleshooting
Message	Fix
'python' is not recognized	Reinstall Python with "Add to PATH" ticked, or try py app.py
Java error, or JAVA_HOME not set	Install Java 17+, then reopen the terminal
No module named pyspark	python -m pip install pyspark
No d1.txt, d2.txt, ... files found	Put the files in the dataset folder next to app.py
No module named tkinter	Reinstall Python with the tcl/tk option selected
Many psutil warnings	Harmless. python -m pip install psutil removes them
>>>>>>> 14c8f6675880f44afcb0b186b911d06d1902440c
