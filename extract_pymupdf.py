import pymupdf

pdf_path = r"C:\Users\fuji\Downloads\svt_7b (1).pdf"
out_path = r"E:\eduai-motion-studio-v3.8.1\soil_pymupdf_56_58.txt"

doc = pymupdf.open(pdf_path)
print("عدد الصفحات:", doc.page_count)
parts = []
for i in range(55, 58):
    if i < doc.page_count:
        page = doc[i]
        parts.append(f"\n===== PAGE {i+1} =====\n")
        parts.append(page.get_text("text") or "")
        parts.append(f"\n----- PAGE {i+1} (rawdict words) -----\n")
        d = page.get_text("rawdict")
        for block in d.get("blocks", []):
            for line in block.get("lines", []):
                spans_text = " ".join(s.get("text","") for s in line.get("spans", []))
                parts.append(spans_text)

with open(out_path, "w", encoding="utf-8") as f:
    f.write("\n".join(parts))
print("تمت الكتابة إلى", out_path)
print("\n".join(parts[:40]))
