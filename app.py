
import sys
import tkinter as tk
from pathlib import Path
from tkinter import ttk, filedialog, messagebox

import positional_index as pi
import ranking
import search
import term_stats as ts
import vectors as vec


BG, WHITE, ACCENT, ACCENT_D = (
    "#f4f6fa",
    "#ffffff",
    "#2563eb",
    "#1d4ed8"
)

TEXT, MUTED, LINE, STRIPE, HEAD = (
    "#1f2937",
    "#6b7280",
    "#e3e7ee",
    "#f7f9fc",
    "#f1f5f9"
)

FONT = "Segoe UI"

OUTPUT_FILE = Path(__file__).parent / "output.txt"


def load_dataset(folder):
    """Load any number of .txt files and rebuild all IR calculations."""

    global current_folder, texts, docs, N, index, tf, wtf, df, idf
    global tfidf, lengths, normalized, TABLES

    current_folder = Path(folder)

    texts = pi.load_docs(current_folder)

    docs = sorted(texts)
    N = len(docs)

    index = pi.build_index(texts)

    tf = ts.raw_tf(index)
    wtf = ts.weighted_tf(tf)

    df = ts.doc_freq(index)
    idf = ts.inverse_df(df, N)

    tfidf = vec.tf_idf(wtf, idf)

    lengths = vec.doc_lengths(tfidf, docs)
    normalized = vec.normalize(tfidf, lengths)

    TABLES = {
        "Positional Index": pi.index_table(index),
        "TF": ts.tf_table(tf, docs),
        "Weighted TF": ts.weighted_tf_table(wtf, docs),
        "DF / IDF": ts.df_idf_table(df, idf),
        "TF-IDF": vec.tfidf_table(tfidf, docs),
        "Doc Lengths": vec.lengths_table(lengths),
        "Normalized": vec.normalized_table(normalized, docs),
    }


def phrase_info(q):
    phrase = search.clean(q)
    phrase_length = len(phrase.split())

    return {
        doc_id: (
            ", ".join(map(str, starts)),
            ", ".join(
                f"{p}-{p + phrase_length - 1}"
                for p in starts
            )
        )
        for doc_id, starts in
        search.phrase_positions(index, phrase).items()
    }


def query(q, mode):

    if mode == "Term":

        clean_query = search.clean(q).lower()
        words = clean_query.split()

        if len(words) != 1:
            raise ValueError("Term Query must contain exactly one word.")

        qterms = words
        matched = sorted(index.get(words[0], {}).keys())

    elif mode == "Phrase":

        clean_query = search.clean(q)

        matched = sorted(
            search.phrase_docs(index, clean_query)
        )

        qterms = clean_query.lower().split()

    else:

        matched, qterms = search.boolean_search(index, q)

    return matched, qterms, ranking.rank(
        matched,
        qterms,
        idf,
        normalized
    )


def text_table(head, rows):

    if not rows:
        return "No rows."

    cols = list(zip(head, *rows))

    widths = [
        max(len(str(value)) for value in col)
        for col in cols
    ]

    line = lambda row: "  ".join(
        str(value).ljust(width)
        for value, width in zip(row, widths)
    )

    return "\n".join(
        [line(head), "-" * len(line(head))]
        + [line(row) for row in rows]
    )


def write_output():

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:

        file.write(
            f"Dataset folder: {current_folder.resolve()}\n"
        )

        file.write(
            f"Number of documents: {N}\n\n"
        )

        for name, (head, rows) in TABLES.items():

            file.write(
                f"===== {name} =====\n"
                f"{text_table(head, rows)}\n\n"
            )


# Load the default dataset or the folder supplied on the command line.

folder = (
    Path(sys.argv[1])
    if len(sys.argv) > 1
    else pi.DEFAULT_DIR
)

try:
    load_dataset(folder)

except Exception as error:
    raise SystemExit(
        f"Could not load dataset: {error}"
    )


def rrect(canvas, x1, y1, x2, y2, radius, **kwargs):

    points = [
        x1 + radius, y1,
        x2 - radius, y1,
        x2, y1,
        x2, y1 + radius,
        x2, y2 - radius,
        x2, y2,
        x2 - radius, y2,
        x1 + radius, y2,
        x1, y2,
        x1, y2 - radius,
        x1, y1 + radius,
        x1, y1
    ]

    return canvas.create_polygon(
        points,
        smooth=True,
        **kwargs
    )


class RoundedEntry(tk.Canvas):

    def __init__(self, parent):

        super().__init__(
            parent,
            height=48,
            bg=BG,
            highlightthickness=0
        )

        self.entry = tk.Entry(
            self,
            bd=0,
            relief="flat",
            bg=WHITE,
            fg=TEXT,
            insertbackground=TEXT,
            font=(FONT, 13)
        )

        self.win = self.create_window(
            22,
            24,
            window=self.entry,
            anchor="w"
        )

        self.bind("<Configure>", self.redraw)

    def redraw(self, event):

        self.delete("bg")

        rrect(
            self,
            1, 1,
            event.width - 1,
            event.height - 1,
            22,
            fill=WHITE,
            outline=LINE,
            tags="bg"
        )

        self.tag_lower("bg")

        self.itemconfigure(
            self.win,
            width=event.width - 44
        )


class RoundedButton(tk.Canvas):

    def __init__(
        self,
        parent,
        text,
        command,
        width=130,
        height=48
    ):

        super().__init__(
            parent,
            width=width,
            height=height,
            bg=BG,
            highlightthickness=0,
            cursor="hand2"
        )

        self.shape = rrect(
            self,
            1, 1,
            width - 1,
            height - 1,
            22,
            fill=ACCENT,
            outline=ACCENT
        )

        self.create_text(
            width / 2,
            height / 2,
            text=text,
            fill="white",
            font=(FONT, 11, "bold")
        )

        self.bind(
            "<Enter>",
            lambda event: self.itemconfigure(
                self.shape,
                fill=ACCENT_D,
                outline=ACCENT_D
            )
        )

        self.bind(
            "<Leave>",
            lambda event: self.itemconfigure(
                self.shape,
                fill=ACCENT,
                outline=ACCENT
            )
        )

        self.bind(
            "<Button-1>",
            lambda event: command()
        )


root = tk.Tk()

root.title("Information Retrieval System")
root.geometry("1150x760")
root.configure(bg=BG)


style = ttk.Style(root)
style.theme_use("clam")

style.configure(
    ".",
    font=(FONT, 10),
    background=WHITE,
    foreground=TEXT
)

style.configure(
    "Treeview",
    background=WHITE,
    fieldbackground=WHITE,
    foreground=TEXT,
    rowheight=32,
    borderwidth=0,
    font=(FONT, 11)
)

style.configure(
    "Treeview.Heading",
    background=HEAD,
    foreground=TEXT,
    relief="flat",
    font=(FONT, 11, "bold"),
    padding=(8, 8)
)

style.map(
    "Treeview",
    background=[("selected", "#dbeafe")],
    foreground=[("selected", TEXT)]
)

style.map(
    "Treeview.Heading",
    background=[("active", "#e2e8f0")]
)

style.configure(
    "TNotebook",
    background=WHITE,
    borderwidth=0,
    tabmargins=(0, 0, 0, 6)
)

style.configure(
    "TNotebook.Tab",
    padding=(16, 9),
    background=WHITE,
    foreground=MUTED,
    font=(FONT, 10),
    borderwidth=0
)

style.map(
    "TNotebook.Tab",
    foreground=[("selected", ACCENT)],
    background=[
        ("selected", WHITE),
        ("active", HEAD)
    ]
)


def build(parent, headings, wide_last=False):

    tree = ttk.Treeview(
        parent,
        columns=headings,
        show="headings",
        selectmode="browse"
    )

    scrollbar = ttk.Scrollbar(
        parent,
        orient="vertical",
        command=tree.yview
    )

    tree.configure(
        yscrollcommand=scrollbar.set
    )

    scrollbar.pack(
        side="right",
        fill="y"
    )

    tree.pack(
        fill="both",
        expand=True
    )

    for i, heading in enumerate(headings):

        last = (
            wide_last
            and i == len(headings) - 1
        )

        left = i == 0 or last

        tree.heading(
            heading,
            text=heading,
            anchor="w" if left else "center"
        )

        tree.column(
            heading,
            width=700 if last else (
                140 if i == 0 else 100
            ),
            anchor="w" if left else "center",
            stretch=(i != 0)
        )

    tree.tag_configure(
        "odd",
        background=STRIPE
    )

    return tree


def fill(tree, rows):

    tree.delete(*tree.get_children())

    for i, row in enumerate(rows):

        tree.insert(
            "",
            "end",
            values=row,
            tags=("odd",) if i % 2 else ()
        )


# Header

header = tk.Frame(root, bg=BG)

header.pack(
    fill="x",
    padx=26,
    pady=(18, 10)
)

tk.Label(
    header,
    text="Information Retrieval System",
    bg=BG,
    fg=TEXT,
    font=(FONT, 20, "bold")
).pack(side="left")


dataset_label = tk.Label(
    header,
    text="",
    bg=BG,
    fg=MUTED,
    font=(FONT, 10)
)

dataset_label.pack(
    side="left",
    padx=14,
    pady=(8, 0)
)


# Search bar

bar = tk.Frame(root, bg=BG)

bar.pack(
    fill="x",
    padx=24
)

search_box = RoundedEntry(bar)
search_box.pack(
    side="left",
    fill="x",
    expand=True
)

entry = search_box.entry

RoundedButton(
    bar,
    "Search",
    lambda: run_search()
).pack(
    side="left",
    padx=(10, 0)
)

RoundedButton(
    bar,
    "Import Dataset",
    lambda: import_dataset(),
    width=155
).pack(
    side="left",
    padx=(10, 0)
)


# Search mode selection

mode_frame = tk.Frame(root, bg=BG)

mode_frame.pack(
    fill="x",
    padx=26,
    pady=(8, 0)
)

tk.Label(
    mode_frame,
    text="Search mode:",
    bg=BG,
    fg=TEXT,
    font=(FONT, 10, "bold")
).pack(side="left")


mode_var = tk.StringVar(value="Phrase")

mode_box = ttk.Combobox(
    mode_frame,
    textvariable=mode_var,
    values=["Term", "Phrase", "Boolean"],
    state="readonly",
    width=14
)

mode_box.pack(
    side="left",
    padx=8
)


# Main content

card = tk.Canvas(
    root,
    bg=BG,
    highlightthickness=0
)

card.pack(
    fill="both",
    expand=True,
    padx=24,
    pady=(12, 20)
)

notebook = ttk.Notebook(card)

card_window = card.create_window(
    14,
    12,
    window=notebook,
    anchor="nw"
)


def draw_card(event):

    card.delete("card")

    rrect(
        card,
        1, 1,
        event.width - 1,
        event.height - 1,
        20,
        fill=WHITE,
        outline=LINE,
        tags="card"
    )

    card.tag_lower("card")

    card.itemconfigure(
        card_window,
        width=event.width - 28,
        height=event.height - 26
    )


card.bind(
    "<Configure>",
    draw_card
)


# Results tab

results_page = tk.Frame(
    notebook,
    bg=WHITE
)

notebook.add(
    results_page,
    text="Results"
)

info = tk.Label(
    results_page,
    bg=WHITE,
    fg=TEXT,
    anchor="w",
    font=(FONT, 11),
    justify="left"
)

info.pack(
    fill="x",
    padx=14,
    pady=10
)

results_tree = build(
    results_page,
    [
        "Rank",
        "Document",
        "Starting positions",
        "Phrase token ranges",
        "Similarity"
    ]
)


# Query Vector tab

query_vector_page = tk.Frame(
    notebook,
    bg=WHITE
)

notebook.add(
    query_vector_page,
    text="Query Vector"
)

query_info = tk.Label(
    query_vector_page,
    bg=WHITE,
    fg=TEXT,
    anchor="w",
    font=(FONT, 11)
)

query_info.pack(
    fill="x",
    padx=14,
    pady=10
)

query_vector_tree = build(
    query_vector_page,
    [
        "Query term",
        "Weighted TF",
        "Query TF-IDF",
        "Normalized query weight"
    ]
)


# Dataset tables

table_pages = []


def refresh_dataset_tables():

    for page in table_pages:

        notebook.forget(page)
        page.destroy()

    table_pages.clear()

    for name, (headings, rows) in TABLES.items():

        page = tk.Frame(
            notebook,
            bg=WHITE
        )

        notebook.add(
            page,
            text=name
        )

        fill(
            build(
                page,
                headings,
                wide_last=(name == "Positional Index")
            ),
            rows
        )

        table_pages.append(page)

    dataset_label.config(
        text=(
            f"{current_folder.name}  ·  "
            f"{N} documents  ·  "
            f"{len(index)} terms"
        )
    )

    write_output()


# Search function

def run_search():

    query_text = entry.get().strip()

    if not query_text:
        return

    mode = mode_var.get()

    try:

        matched, qterms, ranked = query(
            query_text,
            mode
        )

    except Exception as error:

        messagebox.showerror(
            "Search error",
            str(error)
        )

        return

    positions = (
        phrase_info(query_text)
        if mode in ("Term", "Phrase")
        else {}
    )

    rows = []

    for rank_number, (doc_id, score) in enumerate(
        ranked,
        start=1
    ):

        start_positions, token_ranges = positions.get(
            doc_id,
            ("-", "-")
        )

        rows.append(
            [
                rank_number,
                f"d{doc_id}",
                start_positions,
                token_ranges,
                f"{score:.4f}"
            ]
        )

    fill(
        results_tree,
        rows
    )

    info.config(
        text=(
            f"Mode: {mode}     Query: {query_text}\n"
            f"Matching documents: "
            + (
                ", ".join(
                    f"d{doc_id}"
                    for doc_id in matched
                )
                or "none"
            )
        )
    )

    query_length, query_rows = ranking.query_table(
        qterms,
        idf
    )

    query_info.config(
        text=f"Query vector length = {query_length:.6f}"
    )

    fill(
        query_vector_tree,
        query_rows
    )

    notebook.select(results_page)


# Import Dataset function

def import_dataset():

    selected_folder = filedialog.askdirectory(
        title="Select dataset folder"
    )

    if not selected_folder:
        return

    try:

        load_dataset(selected_folder)

        refresh_dataset_tables()

        fill(results_tree, [])
        fill(query_vector_tree, [])

        info.config(
            text="Dataset loaded. Enter a query and press Search.",
            fg=MUTED
        )

        query_info.config(
            text="Enter a query to view its query vector."
        )

        messagebox.showinfo(
            "Dataset imported",
            f"Loaded {N} documents successfully."
        )

    except Exception as error:

        messagebox.showerror(
            "Dataset import failed",
            str(error)
        )


# Keyboard shortcut

entry.bind(
    "<Return>",
    lambda event: run_search()
)


# Initial display

refresh_dataset_tables()

info.config(
    text="Enter a query and press Search.",
    fg=MUTED
)

root.lift()

root.attributes(
    "-topmost",
    True
)

root.after(
    400,
    lambda: root.attributes("-topmost", False)
)

root.mainloop()
