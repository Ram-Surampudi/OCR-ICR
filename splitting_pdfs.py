import fitz 
from pathlib import Path
import pandas as pd
import pytesseract
from pdf2image import convert_from_path
from PIL import Image
from key import keywords , score


input_pdf = "pdfs/"
input_dir = Path("pdfs/")
output_dir = Path("output_pdfs")
output_dir.mkdir(parents=True, exist_ok=True)
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def getOcrOnPdf(pdf_path) :
    print(f'\n working on {pdf_path}')
    poppler_path = r'C:\Program Files\poppler-24.08.0\Library\bin'
    images = convert_from_path(pdf_path, dpi=1020, poppler_path=poppler_path)
    full_text = []
    
    for i, image in enumerate(images):
        print(f'Processing page {i+1}...')
        text = pytesseract.image_to_string(image, lang='eng')
        full_text.append(text)
        print(text)
        input()

    return full_text

def getMatch(text) :
    s = 0;
    inorder = True
    curr = -1
    for k in keywords:
        index = text.find(k)
        if  index != -1:
            s += score[k]
            if inorder :
                inorder = index >= curr
                curr = index
                
    return s + (10 if inorder and s > 60 else 0)


for filePath in input_dir.glob("*.pdf") :
    
    doc = fitz.open(filePath)
    splits = []
    
    pages_text = getOcrOnPdf(filePath)

    for i, page in enumerate(pages_text):
        text = page.replace('\n', '').replace(' ', '').lower()
        c = getMatch(text)
        percentageMatch = round((c/160)*100, 2)
        if percentageMatch > 45 :
            splits.append(i)

            
    if 0 not in splits:
        splits.insert(0, 0)

    splits.append(len(doc))

    for i in range(len(splits) - 1):
        start = splits[i]
        end = splits[i + 1] - 1
        
        new_doc = fitz.open()
        new_doc.insert_pdf(doc, from_page=start, to_page=end)

        new_doc.save(output_dir / f"{filePath.stem}_{i+1}.pdf")

# getOcrOnPdf(Path("webile/pdfs/0001exsingle.pdf"))






# input_pdf = "webile/pdfs/"
# input_dir = Path("webile/pdfs/")
# output_dir = Path("webile/pdfs/output")
# output_dir.mkdir(parents=True, exist_ok=True)

# def getMatch(text) :
#     s = 0;
#     inorder = True
#     curr = -1
#     for k in keywords:
#         index = text.find(k)
#         if  index != -1:
#             s += score[k]
#             if inorder :
#                 inorder = index >= curr
#                 curr = index
                
#     return s + (10 if inorder and s > 60 else 0)


# for filePath in input_dir.glob("*.pdf") :
    
#     doc = fitz.open(filePath)
#     splits = []

#     for i, page in enumerate(doc):
#         text = page.get_text().replace('\n', '').replace(' ', '').lower()
#         c = getMatch(text)
#         percentageMatch = round((c/160)*100, 2)
#         if percentageMatch > 45 :
#             splits.append(i)

            
#     if 0 not in splits:
#         splits.insert(0, 0)

#     splits.append(len(doc))

#     for i in range(len(splits) - 1):
#         start = splits[i]
#         end = splits[i + 1] - 1
        
#         new_doc = fitz.open()
#         new_doc.insert_pdf(doc, from_page=start, to_page=end)

#         new_doc.save(output_dir / f"{filePath.stem}_{i+1}.pdf")