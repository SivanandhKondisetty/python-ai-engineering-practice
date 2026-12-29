"""
Day 29: Safe Unpacking of Nested API Dictionaries
Skills:
- List iteration vs. Dictionary .get()
- Multi-level nested .get(key, {})
- Handling None values with `or` fallback outside .get()
"""

# --- DRILL 1: Basic Missing Key ---
d1 = {"file_name": "notes.pdf"}
status_1 = d1.get("status","UNKNOWN")
print("Drill 1:", status_1)


# --- DRILL 2: Missing Nested Dictionary ---
d2 = {"file_name": "lab.pdf"}  # "meta" is completely missing
# TODO: Grab "meta" (fallback {}), then grab "status" (fallback "MANUAL_REVIEW")
meta_2 = d2.get("meta",{})
status_2 = meta_2.get("status","MANUAL_REVIEW")
print("Drill 2:", status_2)


# --- DRILL 3: The None Trap ---
d3 = {"is_png": False, "status": None}
# TODO: Return "MANUAL_REVIEW" instead of None (put `or` OUTSIDE .get())
status_3 = d3.get("status") or "MANUAL_REVIEW"
print("Drill 3:", status_3)


# --- DRILL 4: Full API Batch (List of Nested Dicts) ---
raw_api_batch = [
    {"file_id": "f_001", "file_name": "CS302_Unit3_Notes.pdf", "meta": {"is_png": False, "status": "ALLOWED: ACADEMIC"}},
    {"file_id": "f_002", "file_name": "diagram_capture.png", "meta": {"is_png": True}},
    {"file_id": "f_003", "file_name": "corrupted_upload.bin"},
    {"file_id": "f_004", "file_name": "scan_2026_12_28.pdf", "meta": {"is_png": False, "status": None}},
    {"file_id": "f_005", "file_name": "hackathon_receipt.pdf", "meta": {"is_png": False, "status": "ALLOWED: ADMIN"}},
]

print("\n--- Drill 4 Output ---")
for item in raw_api_batch:
    # TODO: Unpack file_id, file_name, and meta safely
    file_id = item.get("file_id","UNKNOWN_ID")
    file_name = item.get("file_name","UNKNOWN_FILE")
    meta = item.get("meta",{})


    # TODO: If is_png is True -> "BLOCKED_PNG", else get "status" or "MANUAL_REVIEW"
    if meta.get("is_png") is True:
        final_status = "BLOCKED_PNG"
    else:
        final_status = meta.get("status") or "MANUAL_REVIEW"

    print(f"{file_id} | {file_name} -> {final_status}")
