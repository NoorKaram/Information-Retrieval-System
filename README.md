# Information Retrieval System: Positional Index & TF-IDF Search

A Python-based Information Retrieval System developed for the **Information Storage and Retrieval** course. The project uses **PySpark** to build a positional index from a collection of text documents, calculates TF-IDF weights, supports phrase and Boolean searching, and ranks matching documents using cosine similarity.

The application provides a **Tkinter graphical interface** where users can import datasets, search documents, and explore the indexing and ranking calculations through separate tables.

**Assigned domain:** Healthcare

## Features

- **Positional Index:** Builds an inverted positional index using PySpark, storing the 1-based positions of each term in every document.
- **Term Statistics:** Calculates raw term frequency (TF), weighted TF, document frequency (DF), and inverse document frequency (IDF).
- **TF-IDF Calculations:** Generates the TF-IDF matrix, document vector lengths, and normalized TF-IDF matrix.
- **Phrase Search:** Finds documents where all query terms appear consecutively and in the same order.
- **Boolean Search:** Supports `AND` and `AND NOT` operations between phrases.
- **Document Ranking:** Ranks matching documents by cosine similarity between normalized query and document vectors.
- **Query Vector:** Displays the query's weighted TF, TF-IDF values, vector length, and normalized weights.
- **Dataset Import:** Allows users to select and load another dataset folder directly from the GUI.
- **Calculation Tables:** Displays the positional index and TF-IDF calculations in separate tabs.
- **Output Export:** Writes the dataset calculation tables to `output.txt`.

## How It Works

1. The documents are loaded from the selected dataset folder.
2. PySpark processes the documents and builds the positional index.
3. The system calculates TF, weighted TF, DF, and IDF.
4. It generates the TF-IDF matrix and calculates each document's vector length.
5. The document vectors are normalized.
6. When a query is submitted, the system finds matching documents using the selected search mode.
7. The query vector is calculated and normalized, and matching documents are ranked by cosine similarity.

## Calculation Conventions

| Calculation | Formula |
|---|---|
| Raw TF | Number of occurrences of a term in a document |
| Weighted TF | `1 + log10(TF)` for `TF > 0` |
| DF | Number of documents containing the term |
| IDF | `log10(N / DF)` |
| TF-IDF | `Weighted TF × IDF` |
| Document Vector Length | `sqrt(sum of squared TF-IDF weights)` |
| Normalized TF-IDF | `TF-IDF / Document Vector Length` |
| Cosine Similarity | Dot product of the normalized query and document vectors |

`N` represents the total number of documents in the selected dataset. Terms are converted to lowercase and split using whitespace. Query terms are processed using the same weighting approach, and the query vector is L2-normalized before similarity is calculated.

## Project Structure

```text
Information-Retrieval-System/
│
├── app.py                 # Tkinter GUI, application workflow, dataset import, and output export
├── positional_index.py    # Dataset loading and PySpark positional index construction
├── term_stats.py          # Raw TF, weighted TF, DF, and IDF calculations
├── vectors.py             # TF-IDF, document vector lengths, and normalization
├── search.py              # Phrase search and Boolean search operations
├── ranking.py             # Query vector, cosine similarity, and document ranking
│
├── dataset/               # Default collection of text documents
│   ├── d1.txt
│   ├── d2.txt
│   └── ...
│
└── output.txt             # Exported dataset calculation tables
```

## Requirements

| Requirement | Version / Notes | Download |
|---|---|---|
| Python | 3.9 or newer | [Python Downloads](https://www.python.org/downloads/) |
| Java | 17 or newer | [Eclipse Temurin](https://adoptium.net/) |
| PySpark | Install with pip | `python -m pip install pyspark` |
| Tkinter | Included with standard Python installations on many platforms | See the installation note below |

**Windows note:** When installing Python, enable **Add python.exe to PATH** and make sure the **Tcl/Tk and IDLE** option is selected so that Tkinter is available.

### Check Your Installation

Run these commands in a terminal:

```bash
python --version
java -version
python -m pip show pyspark
python -c "import tkinter; print('tkinter ok')"
```

## Installation

Clone the repository and move into the project folder:

```bash
git clone <repository-url>
cd Information-Retrieval-System
```

Install PySpark:

```bash
python -m pip install pyspark
```

## Running the Application

Start the application using the default dataset:

```bash
python app.py
```

You can also provide a dataset folder path when launching the application:

```bash
python app.py path/to/your/dataset
```

PySpark initializes and builds the positional index before the application window appears. The first startup may take a little time.

## Using the Application

### 1. Search

- Enter your query in the search field.
- Select a search mode: **Phrase** or **Boolean**.
- Click **Search** or press **Enter**.
- The **Results** tab displays the matching documents and their ranking information.

### 2. Search Modes

**Phrase Search**

Finds documents in which the query terms appear next to each other, in the same order.

Examples:

```text
patient care
"patient care"
medical research
```

Quotation marks are optional for phrase queries.

**Boolean Search**

Supports the following operators between phrases:

| Operator | Meaning |
|---|---|
| `AND` | Returns documents that contain both phrases. |
| `AND NOT` | Returns documents that contain the first phrase but do not contain the second phrase. |

Examples:

```text
patient care AND medical research
patient care AND NOT medical research
"patient care" AND "medical research"
```

The Boolean operators must be written in uppercase. Quotation marks around phrases are optional.

### 3. Results Tab

The Results tab displays:

- **Rank:** The document's position in the ranked results.
- **Document:** The matching document ID.
- **Starting positions:** The starting token positions of phrase matches (for Phrase mode).
- **Phrase token ranges:** The token range covered by each phrase match (for Phrase mode).
- **Similarity:** The cosine similarity score between the query and document vectors.

For Boolean searches, starting positions and phrase token ranges are not displayed; these columns show `-`.

### 4. Query Vector Tab

After a search, this tab displays the query-vector calculations:

- Query term
- Weighted TF
- Query TF-IDF
- Normalized query weight
- Query vector length

### 5. Dataset Calculation Tabs

The application provides separate tabs for:

- Positional Index
- TF
- Weighted TF
- DF / IDF
- TF-IDF
- Doc Lengths
- Normalized

### 6. Importing Another Dataset

Click **Import Dataset** and select the folder containing the documents. The application loads the selected dataset, rebuilds the index and calculations, refreshes the tables, and updates the dataset information displayed in the window.

## Using a Different Dataset

You can use the default `dataset` folder or import another folder through the GUI. You can also pass a folder path when starting the application:

```bash
python app.py other_folder
```

The selected folder must:

- Exist and contain at least one `.txt` file.
- Contain plain-text documents encoded as UTF-8 (a UTF-8 BOM is also supported).
- Use whitespace-separated terms. The current implementation lowercases text and splits it on whitespace; it does not remove punctuation or perform stemming.

The application reads all `.txt` files in the selected folder. Files are sorted by filename, and internal document IDs (`d1`, `d2`, and so on) are assigned in that order. The files do not need to be named `d1.txt`, `d2.txt`, etc.

## Output File

The application creates or updates `output.txt` in the project folder. It contains the selected dataset folder, the number of documents, and the calculation tables:

- Positional Index
- TF
- Weighted TF
- DF / IDF
- TF-IDF
- Doc Lengths
- Normalized

The output file contains the dataset calculation tables; search results and query-vector details are displayed in the GUI.

## Team

| Member | File | Responsibility |
|---|---|---|
| Noor | `positional_index.py` | Dataset loading and Spark positional index |
| Sara | `term_stats.py` | Raw TF, weighted TF, DF, and IDF |
| Rodina | `vectors.py` | TF-IDF, vector lengths, and normalized matrix |
| Asmaa | `search.py` | Phrase search, AND, and AND NOT |
| Manar | `ranking.py` | Query vector, cosine similarity, and ranking |
| Nourhan | `app.py` | GUI, module integration, dataset import, and output export |

## Troubleshooting

| Problem | Possible fix |
|---|---|
| `'python' is not recognized` | Reinstall Python with **Add python.exe to PATH** enabled, or try `py app.py`. |
| Java error or `JAVA_HOME` is not set | Install Java 17 or newer, then reopen the terminal. |
| `No module named pyspark` | Run `python -m pip install pyspark`. |
| No `.txt` documents found | Make sure the selected dataset folder exists and contains at least one `.txt` file. |
| `No module named tkinter` | Reinstall Python with the Tcl/Tk option enabled. |
| The application takes time to open | Allow PySpark a little time to initialize and build the index, especially on the first run. |

---

**Course:** Information Storage and Retrieval  
**Project Domain:** Healthcare
