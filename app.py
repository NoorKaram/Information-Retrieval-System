import sys
import tkinter as tk
from pathlib import Path
from tkinter import ttk

import positional_index as pi
import ranking
import search
import term_stats as ts
import vectors as vec

folder = Path(sys.argv[1]) if len(sys.argv) > 1 else pi.DEFAULT_DIR
texts = pi.load_docs(folder)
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
    """Start positions and token ranges (plain phrase queries only)."""
    if " AND " in q:
        return {}
    phrase = search.clean(q)
    n = len(phrase.split())
    return {d: (", ".join(map(str, s)), ", ".join(f"{p}-{p + n - 1}" for p in s))
            for d, s in search.phrase_positions(index, phrase).items()}

def query(q):
    matched, qterms = search.boolean_search(index, q)
    return matched, ranking.rank(matched, qterms, idf, normalized)

def text_table(head, rows):
    cols = list(zip(head, *rows))
    wd = [max(len(str(c)) for c in col) for col in cols]
    line = lambda r: "  ".join(str(c).ljust(x) for c, x in zip(r, wd))
    return "\n".join([line(head), "-" * len(line(head))] + [line(r) for r in rows])

with open(Path(__file__).parent / "output.txt", "w", encoding="utf-8") as f:
    for name, (head, rows) in TABLES.items():
        f.write(f"===== {name} =====\n{text_table(head, rows)}\n\n")

BG, WHITE, ACCENT, ACCENT_D = "#f4f6fa", "#ffffff", "#2563eb", "#1d4ed8"
TEXT, MUTED, LINE, STRIPE, HEAD = "#1f2937", "#6b7280", "#e3e7ee", "#f7f9fc", "#f1f5f9"
FONT = "Segoe UI"

def rrect(c, x1, y1, x2, y2, r, **kw):
    pts = [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r, x2, y2 - r, x2, y2,
           x2 - r, y2, x1 + r, y2, x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]
    return c.create_polygon(pts, smooth=True, **kw)

class RoundedEntry(tk.Canvas):
    def __init__(self, parent):
        super().__init__(parent, height=48, bg=BG, highlightthickness=0)
        self.entry = tk.Entry(self, bd=0, relief="flat", bg=WHITE, fg=TEXT,
                              insertbackground=TEXT, font=(FONT, 13))
        self.win = self.create_window(22, 24, window=self.entry, anchor="w")
        self.bind("<Configure>", self.redraw)

    def redraw(self, e):
        self.delete("bg")
        rrect(self, 1, 1, e.width - 1, e.height - 1, 22, fill=WHITE, outline=LINE, tags="bg")
        self.tag_lower("bg")
        self.itemconfigure(self.win, width=e.width - 44)

class RoundedButton(tk.Canvas):
    def __init__(self, parent, text, command, w=130, h=48):
        super().__init__(parent, width=w, height=h, bg=BG, highlightthickness=0, cursor="hand2")
        self.shape = rrect(self, 1, 1, w - 1, h - 1, 22, fill=ACCENT, outline=ACCENT)
        self.create_text(w / 2, h / 2, text=text, fill="white", font=(FONT, 12, "bold"))
        self.bind("<Enter>", lambda e: self.itemconfigure(self.shape, fill=ACCENT_D, outline=ACCENT_D))
        self.bind("<Leave>", lambda e: self.itemconfigure(self.shape, fill=ACCENT, outline=ACCENT))
        self.bind("<Button-1>", lambda e: command())

root = tk.Tk()
root.title("Information Retrieval System")
root.geometry("1100x720")
root.configure(bg=BG)

st = ttk.Style(root)
st.theme_use("clam")
st.configure(".", font=(FONT, 10), background=WHITE, foreground=TEXT)
st.configure("Treeview", background=WHITE, fieldbackground=WHITE, foreground=TEXT,
             rowheight=32, borderwidth=0, font=(FONT, 11))
st.configure("Treeview.Heading", background=HEAD, foreground=TEXT, relief="flat",
             font=(FONT, 11, "bold"), padding=(8, 8))
st.map("Treeview", background=[("selected", "#dbeafe")], foreground=[("selected", TEXT)])
st.map("Treeview.Heading", background=[("active", "#e2e8f0")])
st.configure("TNotebook", background=WHITE, borderwidth=0, tabmargins=(0, 0, 0, 6))
st.configure("TNotebook.Tab", padding=(16, 9), background=WHITE, foreground=MUTED,
             font=(FONT, 10), borderwidth=0)
st.map("TNotebook.Tab", foreground=[("selected", ACCENT)],
       background=[("selected", WHITE), ("active", HEAD)])
for o in ("Vertical.TScrollbar", "Horizontal.TScrollbar"):
    st.configure(o, background="#d5dbe5", troughcolor=WHITE, bordercolor=WHITE,
                 arrowcolor=MUTED, lightcolor="#d5dbe5", darkcolor="#d5dbe5", relief="flat")

top = tk.Frame(root, bg=BG)
top.pack(fill="x", padx=26, pady=(20, 12))
tk.Label(top, text="Information Retrieval System", bg=BG, fg=TEXT,
         font=(FONT, 20, "bold")).pack(side="left")
tk.Label(top, text=f"{folder.resolve().name}  ·  {N} documents  ·  {len(index)} terms",
         bg=BG, fg=MUTED, font=(FONT, 11)).pack(side="left", padx=14, pady=(8, 0))

bar = tk.Frame(root, bg=BG)
bar.pack(fill="x", padx=24)
search_box = RoundedEntry(bar)
search_box.pack(side="left", fill="x", expand=True)
entry = search_box.entry
RoundedButton(bar, "Search", lambda: run()).pack(side="left", padx=(12, 0))

card = tk.Canvas(root, bg=BG, highlightthickness=0)
card.pack(fill="both", expand=True, padx=24, pady=(16, 24))
nb = ttk.Notebook(card)
card_win = card.create_window(14, 12, window=nb, anchor="nw")

def draw_card(e):
    card.delete("card")
    rrect(card, 1, 1, e.width - 1, e.height - 1, 20, fill=WHITE, outline=LINE, tags="card")
    card.tag_lower("card")
    card.itemconfigure(card_win, width=e.width - 28, height=e.height - 26)

card.bind("<Configure>", draw_card)

def build(page, head, wide_last=False):
    tv = ttk.Treeview(page, columns=head, show="headings", selectmode="browse")
    sb = ttk.Scrollbar(page, orient="vertical", command=tv.yview)
    tv.configure(yscrollcommand=sb.set)
    sb.pack(side="right", fill="y")
    tv.pack(fill="both", expand=True)
    for i, c in enumerate(head):
        last = wide_last and i == len(head) - 1
        left = i == 0 or last
        tv.heading(c, text=c, anchor="w" if left else "center")
        tv.column(c, width=700 if last else (140 if i == 0 else 90),
                  anchor="w" if left else "center", stretch=(i != 0))
    tv.tag_configure("odd", background=STRIPE)
    return tv

def fill(tv, rows):
    tv.delete(*tv.get_children())
    for i, r in enumerate(rows):
        tv.insert("", "end", values=r, tags=("odd",) if i % 2 else ())

res_page = tk.Frame(nb, bg=WHITE)
nb.add(res_page, text="Results")
info = tk.Label(res_page, bg=WHITE, fg=TEXT, anchor="w", font=(FONT, 12))
info.pack(fill="x", padx=14, pady=10)
res = build(res_page, ["Document", "Starting positions", "Phrase token ranges", "Similarity"])

qv_page = tk.Frame(nb, bg=WHITE)
nb.add(qv_page, text="Query Vector")
qinfo = tk.Label(qv_page, bg=WHITE, fg=TEXT, anchor="w", font=(FONT, 12))
qinfo.pack(fill="x", padx=14, pady=10)
qtv = build(qv_page, ["Query term", "Weighted TF", "Query TF-IDF", "Normalized query weight"])

for name, (head, rows) in TABLES.items():
    page = tk.Frame(nb, bg=WHITE)
    nb.add(page, text=name)
    fill(build(page, head, wide_last=(name == "Positional Index")), rows)

def run(q=None):
    if q is not None:
        entry.delete(0, "end")
        entry.insert(0, q)
    if not entry.get().strip():
        return
    matched, ranked = query(entry.get())
    info.config(fg=TEXT, text=f"Query: {entry.get()}      Matching documents: "
                     + (", ".join(f"d{d}" for d in matched) or "none"))
    pos = phrase_info(entry.get())
    fill(res, [[f"d{d}", *pos.get(d, ("-", "-")), f"{s:.4f}"] for d, s in ranked])
    _, qterms = search.boolean_search(index, entry.get())
    qlen, qrows = ranking.query_table(qterms, idf)
    qinfo.config(text=f"Query vector length = {qlen:.6f}")
    fill(qtv, qrows)
    nb.select(res_page)

entry.bind("<Return>", lambda e: run())
info.config(text="Type a query above and press Search.", fg=MUTED)
root.lift()
root.attributes("-topmost", True)
root.after(400, lambda: root.attributes("-topmost", False))
root.mainloop()
