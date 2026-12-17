import sys
pdf_path = r"C:\Users\fuji\Downloads\svt_7b (1).pdf"
out_path = r"E:\eduai-motion-studio-v3.8.1\soil_pages_56_58.txt"

text = ""
try:
    import PyPDF2
    reader = PyPDF2.PdfReader(pdf_path)
    print("عدد الصفحات:", len(reader.pages))
    # الصفحات 56 إلى 58 (فهرسة من 1 ->索引 55 إلى 57)
    for i in range(55, 58):
        if i < len(reader.pages):
            page = reader.pages[i]
            text += f"\n===== PAGE {i+1} =====\n"
            text += (page.extract_text() or "") + "\n"
except Exception as e:
    print("PyPDF2 فشل:", e)
    try:
        import pdfplumber
        with pdfplumber.open(pdf_path) as pdf:
            print("عدد الصفحات:", len(pdf.pages))
            for i in range(55, 58):
                if i < len(pdf.pages):
                    page = pdf.pages[i]
                    text += f"\n===== PAGE {i+1} =====\n"
                    text += (page.extract_text() or "") + "\n"
    except Exception as e2:
        print("pdfplumber فشل:", e2)

with open(out_path, "w", encoding="utf-8") as f:
    f.write(text)
print("تمت الكتابة إلى", out_path)
print("--- بداية المحتوى ---")
print(text[:3000])
