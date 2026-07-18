from pdf2docx import Converter
pdf_file=r"C:\Users\Denisse\Downloads\BOOKLET INGLÉS 2 unit3.pdf"
docx_file=r"C:\Users\Denisse\Downloads\BOOKLET INGLÉS 2 unit3.docx"
cv=Converter(pdf_file)
cv.convert(docx_file)
cv.close()
print("PDF converted to DOCX successfully")