#!/usr/bin/env python3
# scripts/import_pubs.py
#
# Usage:
#   python scripts/import_pubs.py data/aimi-publications.bib
#
# Requires:
#   pip install bibtexparser python-slugify pyyaml

import sys, re, shutil, unicodedata
from pathlib import Path
import bibtexparser
from slugify import slugify
import yaml
from datetime import date

# ---------- config ----------
REPO_ROOT = Path(__file__).resolve().parents[1]
PUB_DIR   = REPO_ROOT / "content" / "publication"
AUTHORS_DIR = REPO_ROOT / "content" / "authors"
MAP_FILE = REPO_ROOT / "data" / "authors_map.yaml"  # valgfritt
OVERWRITE = False  # sett True hvis du vil overskrive eksisterende
# ---------------------------

MONTHS = {
    "jan": 1, "january": 1,
    "feb": 2, "february": 2,
    "mar": 3, "march": 3,
    "apr": 4, "april": 4,
    "may": 5,
    "jun": 6, "june": 6,
    "jul": 7, "july": 7,
    "aug": 8, "august": 8,
    "sep": 9, "september": 9,
    "oct": 10, "october": 10,
    "nov": 11, "november": 11,
    "dec": 12, "december": 12,
}

TYPE_MAP = {
    "article": "2",          # journal
    "inproceedings": "1",    # conference
    "conference": "1",
    "proceedings": "1",
    "incollection": "6",     # book section
    "book": "5",
    "phdthesis": "4",        # report/thesis
    "mastersthesis": "4",
    "techreport": "4",
    "unpublished": "0",
    "misc": "0",
    "preprint": "3",
}

def load_name_map():
    if MAP_FILE.exists():
        with open(MAP_FILE, "r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}
    return {}

def normalize_authors(raw):
    """
    Parse BibTeX 'author' string -> list of display names.
    Handles 'Last, First and Last2, First2' and 'First Last and First2 Last2'.
    """
    if not raw:
        return []
    parts = [p.strip() for p in re.split(r"\s+and\s+", raw, flags=re.IGNORECASE)]
    names = []
    for p in parts:
        if "," in p:
            last, first = [x.strip() for x in p.split(",", 1)]
            names.append(f"{first} {last}".strip())
        else:
            names.append(p)
    return names

def author_slugs(display_names, mapping):
    """
    For hver display name: hvis mapping har entry -> bruk den sluggen,
    ellers hvis det finnes en mappe i content/authors/ med tilnærmet slag
    -> bruk den, ellers returner display name (temaet viser da navnet).
    """
    slugs_or_names = []
    for name in display_names:
        if mapping and name in mapping:
            slugs_or_names.append(mapping[name])
            continue
        # se om det finnes en tilsvarende authors-mappe
        guessed = slugify(name)
        if (AUTHORS_DIR / guessed).exists():
            slugs_or_names.append(guessed)
        else:
            # fallback: la navnet stå som tekst
            slugs_or_names.append(name)
    return slugs_or_names

def ym_to_date(year, month):
    try:
        y = int(year)
    except Exception:
        return date(1900,1,1)
    if not month:
        m = 1
    else:
        m = MONTHS.get(str(month).lower(), None)
        if m is None:
            # kanskje tall?
            try:
                m = int(month)
            except Exception:
                m = 1
    return date(y, m, 1)

def pick(field, *alts):
    for k in (field, *alts):
        v = k if isinstance(field, str) else None

def ensure_dir(d):
    d.mkdir(parents=True, exist_ok=True)

def main(bib_path):
    with open(bib_path, "r", encoding="utf-8") as f:
        db = bibtexparser.load(f)

    mapping = load_name_map()
    ensure_dir(PUB_DIR)

    created, skipped = 0, 0

    for entry in db.entries:
        btype = entry.get("ENTRYTYPE", "misc").lower()
        title = entry.get("title", "").strip().replace("\n", " ")
        title_clean = re.sub(r"[{}]", "", title)  # fjern bibtex-braces
        if not title_clean:
            skipped += 1
            continue

        slug = slugify(title_clean)[:80]
        outdir = PUB_DIR / slug

        if outdir.exists() and not OVERWRITE:
            skipped += 1
            continue

        # Dato
        year = entry.get("year", "")
        month = entry.get("month", "")
        d = ym_to_date(year, month)
        date_str = d.isoformat()

        # Forfattere
        display_names = normalize_authors(entry.get("author", ""))
        authors_field = author_slugs(display_names, mapping)

        # Type -> publication_types
        ptype = TYPE_MAP.get(btype, "0")

        # Journal/venue
        journal = entry.get("journal") or entry.get("booktitle") or ""

        # DOI/URL/PDF
        doi = entry.get("doi", "").strip()
        url = entry.get("url", "").strip()
        url_final = f"https://doi.org/{doi}" if doi else (url or "")
        # Mendeley/Zotero kan ha 'file' felt som peker på lokal PDF – ignoreres her
        url_pdf = entry.get("pdf", "").strip() or ""

        abstract = re.sub(r"\s+", " ", entry.get("abstract", "")).strip()

        # Skriv ut
        ensure_dir(outdir)

        # index.md
        fm = {
            "title": title_clean,
            "authors": authors_field,          # slugs eller navn
            "date": date_str,
            "publishDate": date_str,
            "publication_types": [ptype],
            "publication": f"*{journal}*" if journal else "",
            "doi": doi if doi else "",
            "url": url_final if url_final else "",
            "url_pdf": url_pdf if url_pdf else "",
            "abstract": abstract,
            "featured": False,
        }

        # Rydd tomme felt
        fm = {k: v for k, v in fm.items() if v not in ("", [], {})}

        index_md = "---\n" + yaml.safe_dump(
            fm, sort_keys=False, allow_unicode=True
        ) + "---\n"

        (outdir / "index.md").write_text(index_md, encoding="utf-8")

        # cite.bib
        single_db = bibtexparser.bibdatabase.BibDatabase()
        single_db.entries = [entry]
        writer = bibtexparser.bwriter.BibTexWriter()
        (outdir / "cite.bib").write_text(writer.write(single_db), encoding="utf-8")

        created += 1

    print(f"Imported: {created}, skipped (exists): {skipped}")
    print(f"Output -> {PUB_DIR}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scripts/import_pubs.py path/to/library.bib")
        sys.exit(1)
    main(Path(sys.argv[1]))
