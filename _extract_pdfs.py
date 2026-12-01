from pathlib import Path

downloads = Path(r"C:\Users\SOS-HOME\Downloads")
desktop = Path(r"C:\Users\SOS-HOME\Desktop")

paths = [
    downloads / "1 - Installation de l'environment_WSL (1).pdf",
    downloads / "Atelier 1 - Installation & Configuration de l'environnement.pdf",
]

for pattern in ["*Vagrant*.pdf", "*Installation*Vagrant*.pdf", "*Installation Vagrant*.pdf"]:
    paths.extend(downloads.glob(pattern))
    paths.extend(desktop.rglob(pattern))

# unique existing
seen = set()
unique = []
for p in paths:
    s = str(p)
    if s not in seen and p.exists():
        seen.add(s)
        unique.append(p)

print("FOUND:")
for p in unique:
    print(" -", p)

# try extractors
extractor = None
try:
    import pypdf
    def extract(path):
        reader = pypdf.PdfReader(str(path))
        return "\n".join((page.extract_text() or "") for page in reader.pages)
    extractor = "pypdf"
except Exception:
    try:
        import PyPDF2
        def extract(path):
            reader = PyPDF2.PdfReader(open(path, "rb"))
            return "\n".join((page.extract_text() or "") for page in reader.pages)
        extractor = "PyPDF2"
    except Exception:
        try:
            import fitz
            def extract(path):
                doc = fitz.open(str(path))
                return "\n".join(page.get_text() for page in doc)
            extractor = "fitz"
        except Exception:
            extractor = None

print("EXTRACTOR:", extractor)
if not extractor:
    raise SystemExit("No PDF library")

out_dir = Path(r"C:\Users\SOS-HOME\Desktop\autoloc-api\_pdf_extract")
out_dir.mkdir(exist_ok=True)

for p in unique:
    text = extract(p)
    safe = p.stem[:80].replace(" ", "_").replace("&", "et")
    out = out_dir / f"{safe}.txt"
    out.write_text(text, encoding="utf-8", errors="replace")
    print("WROTE", out, "chars=", len(text))
