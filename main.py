import os

ENTRY = """Clean a messy imported list in one cell (Google Sheets)
Paste in B2:
=LET(c,MAP(A2:A,LAMBDA(x,LOWER(TRIM(x)))),IFERROR(SORT(UNIQUE(FILTER(c,c<>""))),""))
It trims spaces, lowercases, drops blanks, removes duplicates, sorts A to Z, and spills. Empty input shows blank, not an error. It updates as column A grows: no helper columns, no dragging down, no manual dedupe.

Example
Input A2:A6 | Result B2:B3
" Ana@X.com " | ana@x.com
ana@x.com | budi@x.com
(blank)
Budi@x.com
" ana@X.com"

When to use: after every import of emails, names, SKUs, or tags from a form, CSV, or chat paste, before mailing, joining, or counting them.

Error checklist
1. #REF! means the spill is blocked. Clear the cells below B2.
2. Header in the result? Start at A2, not A1.
3. #ERROR! in some locales means swap commas for semicolons.
4. Numbers come out as text, so expect text when joining IDs later.
5. Typos survive. It fixes spacing and case, not ana@x.con.
"""


def main():
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError("entry must be 1 to 1000 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
