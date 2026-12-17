import pdfplumber
from itertools import groupby

pdf_path = r"C:\Users\fuji\Downloads\svt_7b (1).pdf"
out_path = r"E:\eduai-motion-studio-v3.8.1\soil_pages_56_58_detailed.txt"

parts = []
with pdfplumber.open(pdf_path) as pdf:
    for i in range(55, 58):
        page = pdf.pages[i]
        parts.append(f"\n===== PAGE {i+1} (layout) =====\n")
        t = page.extract_text(layout=True) or ""
        parts.append(t)
        parts.append(f"\n===== PAGE {i+1} (words by line) =====\n")
        words = page.extract_words() or []
        def keyf(w): return round(w['top'], 1)
        for top, group in groupby(sorted(words, key=keyf), key=keyf):
            gw = sorted(group, key=lambda w: w['x0'])
            line = " ".join(w['text'] for w in gw)
            parts.append(line)
        parts.append(f"\n===== PAGE {i+1} (fonts) =====\n")
        for f in page.fonts:
            parts.append(str(f))

with open(out_path, "w", encoding="utf-8") as f:
    f.write("\n".join(parts))
print("تم الكتابة إلى", out_path)
