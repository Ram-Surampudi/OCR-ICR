from pathlib import Path
import json
import re
from rapidfuzz import fuzz


# the main objective of this file is to compare original jsons with generated jsons


output_dir = Path("compare")
output_dir.mkdir(exist_ok=True)

def normalize(val):
    if val is None:
        return ""
    val = str(val).lower().strip()
    val = re.sub(r'[^a-z0-9]', '', val)
    return val

def smart_compare(v1, v2):
    n1 = normalize(v1)
    n2 = normalize(v2)

    if n1 == n2:
        return 100

    return fuzz.ratio(n1, n2)

def compare_with_details(data1, data2, path=""):
    matched = []
    mismatched = []
    total = 0
    match_count = 0

    if isinstance(data1, dict) and isinstance(data2, dict):
        for key in data1:
            if key in data2:
                new_path = f"{path}.{key}" if path else key
                m, mm, t, mc = compare_with_details(data1[key], data2[key], new_path)
                matched.extend(m)
                mismatched.extend(mm)
                total += t
                match_count += mc

    elif isinstance(data1, list) and isinstance(data2, list):
        for i in range(min(len(data1), len(data2))):
            new_path = f"{path}[{i}]"
            m, mm, t, mc = compare_with_details(data1[i], data2[i], new_path)
            matched.extend(m)
            mismatched.extend(mm)
            total += t
            match_count += mc

    else:
        total += 1
        score = smart_compare(data1, data2)

        if score >= 85:
            matched.append({
                "field": path,
                "chat-gpt_value": data1,
                "original_value": data2,
                "score": round(score, 2)
            })
            match_count += 1
        else:
            mismatched.append({
                "field": path,
                "chat-gpt_value": data1,
                "original_value": data2,
                "score": round(score, 2)
            })

    return matched, mismatched, total, match_count

def run_comparison(file1, file2):
    with open(file1) as f1, open(file2) as f2:
        json1 = json.load(f1)
        json2 = json.load(f2)

    matched, mismatched, total, match_count = compare_with_details(json1, json2)

    percentage = (match_count / total) * 100 if total else 100

    print(f"SMART MATCH RESULT")
    print(f"Match %: {percentage:.2f}")
    print(f"Matched Fields: {match_count}")
    print(f"Total Fields: {total}")
    print(f"Mismatched Fields: {len(mismatched)}")

    name1 = Path(file1).stem
    name2 = Path(file2).stem

    report_filename = output_dir / f"{name1}_comparison.json"
    report_filename = str(report_filename).replace(" ", "_")

    report = {
        "file1": name1,
        "file2": name2,
        "match_percentage": percentage,
        "matched_count": match_count,
        "total_fields": total,
        "matched": matched,
        "mismatched": mismatched
    }

    with open(report_filename, "w") as f:
        json.dump(report, f, indent=2)

    print(f"Report saved as: {report_filename}")

def batch_compare(folder_model, folder_original):
    folder_model = Path(folder_model)
    folder_original = Path(folder_original)

    if not folder_model.exists() or not folder_original.exists():
        print("Invalid folder paths")
        return

    files = list(folder_model.glob("*.json"))

    if not files:
        print("No JSON files found in model folder")
        return

    for file1 in files:
        file2 = folder_original / file1.name

        if not file2.exists():
            print(f"Skipping (no matching original): {file1.name}")
            continue

        print(f"Comparing: {file1.name}")
        run_comparison(str(file1), str(file2))


# ---------- RUN ----------
if __name__ == "__main__":
    batch_compare(
        folder_model="json_outputs",
        folder_original="original_data"
    )