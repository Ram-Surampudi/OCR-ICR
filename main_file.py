import fitz
import os
import cv2
import numpy as np
import base64
import json
from pathlib import Path
from openai import OpenAI
from dataJson import prompt , chat_gpt_api_key


if chat_gpt_api_key == "" :
    print("please add your api key in dataJson file")
    exit()

client = OpenAI(api_key=chat_gpt_api_key)

input_path = Path("output_pdfs")
output_dir = Path("json_outputs")
preprocessed_pdfs = Path("preprocessed_pdfs")
os.makedirs(output_dir, exist_ok=True)
os.makedirs(preprocessed_pdfs, exist_ok=True)

def pdf_to_images(pdf_path):
    doc = fitz.open(pdf_path)
    images = []

    for page in doc:
        mat = fitz.Matrix(2, 2)
        pix = page.get_pixmap(matrix=mat)

        img = np.frombuffer(pix.samples, dtype=np.uint8)
        img = img.reshape(pix.height, pix.width, pix.n)

        if pix.n == 4:
            img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)

        images.append(img)

    return images


# ---------------- PREPROCESS ----------------
def method_morph_subtraction(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY_INV)

    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, 24))
    v_lines = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel)

    num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(v_lines)

    candidates = []
    for i in range(1, num_labels):
        x, y, w, h, area = stats[i]
        if 18 <= h <= 30 and w <= 3:
            candidates.append((i, x, y, w, h))

    candidates = sorted(candidates, key=lambda c: c[2])

    rows = {}
    for comp in candidates:
        key = round(comp[2] / 25)
        rows.setdefault(key, []).append(comp)

    selected = []

    for row in rows.values():
        if len(row) < 3:
            continue

        row = sorted(row, key=lambda c: c[1])
        xs = np.array([c[1] for c in row])
        spacings = np.diff(xs)

        chunks = np.split(row, np.where(spacings > 30)[0] + 1) if np.any(spacings > 30) else [row]

        for chunk in chunks:
            if len(chunk) <= 3:
                continue

            keep = np.ones(len(chunk), dtype=bool)
            chunkXs = np.array([c[1] for c in chunk])
            spacings = np.diff(chunkXs)

            i = 0
            while i < len(spacings):
                if spacings[i] < 20:
                    keep[i + 1] = False
                i += 1

            selected.extend([c for k, c in zip(keep, chunk) if k])

    mask = np.zeros_like(gray)

    for comp in selected:
        mask[labels == comp[0]] = 255

    mask = cv2.dilate(mask, np.ones((3, 3), np.uint8), iterations=1)
    cleaned = cv2.inpaint(gray, mask, 1, cv2.INPAINT_TELEA)

    return cleaned


# ---------------- IMAGE → BASE64 ----------------
def encode_image(img):
    success, buffer = cv2.imencode(".png", img)
    return base64.b64encode(buffer.tobytes()).decode()


# ---------------- EXTRACT JSON ----------------
def extract_from_images(images , pdf_name):
    content = [
        {"type": "text", "text": "Extract all structured data from this form. Output must be valid JSON"}
    ]

    for img in images:
        base64_img = encode_image(img)

        content.append({
            "type": "image_url",
            "image_url": {
                "url": f"data:image/png;base64,{base64_img}"
            }
        })

    response = client.chat.completions.create(
        model="gpt-5.1",
        # model="google/gemma-4-26b-a4b-it:free",
        temperature=0,
        messages=[
            {"role": "system", "content": prompt(pdf_name)},
            {"role": "user", "content": content}
        ]
    )

    return response.choices[0].message.content


# ---------------- SAVE JSON ----------------
def save_json(output_text, output_path):
    try:
        data = json.loads(output_text)

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

        print(f"Saved JSON: {output_path}")

    except json.JSONDecodeError:
        with open(output_path.with_suffix(".txt"), "w", encoding="utf-8") as f:
            f.write(output_text)

        print(f"Invalid JSON, saved raw text: {output_path}")
        
def save_cleaned_pdf(images, output_path):
    doc = fitz.open()

    for img in images:
        success, buffer = cv2.imencode(".png", img)
        img_bytes = buffer.tobytes()

        img_pdf = fitz.open("pdf", fitz.open("png", img_bytes).convert_to_pdf())
        doc.insert_pdf(img_pdf)

    doc.save(output_path)
    doc.close()


# ---------------- MAIN PIPELINE ----------------
def process_pdf(pdf_path):
    images = pdf_to_images(pdf_path)

    cleaned_images = [method_morph_subtraction(img) for img in images]
    
    #below two lines are optional , comment this if preprocessed file is not required to be saved
    pdf_output_path = preprocessed_pdfs / f"{pdf_path.stem}_cleaned.pdf"
    save_cleaned_pdf(cleaned_images, pdf_output_path) 

    result = extract_from_images(cleaned_images, pdf_path.stem )

    output_file = output_dir / f"{pdf_path.stem}.json"
    save_json(result, output_file)


# ---------------- RUN ----------------
for filePath in input_path.glob("*.pdf"):
    if "Uncategorized" not in filePath.stem : 
        process_pdf(filePath)