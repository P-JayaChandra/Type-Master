"""Portable CSV/JSON export shaping for race history."""
import csv
import io
import json

EXPORT_FIELDS=("created_at","player_name","wpm","accuracy","place","duration")

def clean_export_row(row: dict) -> dict:
    return {key:row.get(key) for key in EXPORT_FIELDS}

def to_csv(rows: list[dict]) -> str:
    output=io.StringIO(newline=""); writer=csv.DictWriter(output,fieldnames=EXPORT_FIELDS,extrasaction="ignore")
    writer.writeheader()
    for row in rows: writer.writerow(clean_export_row(row))
    return output.getvalue()

def to_json(rows: list[dict],pretty: bool=True) -> str:
    payload={"format":"typemaster-race-history","version":1,"results":[clean_export_row(row) for row in rows]}
    return json.dumps(payload,ensure_ascii=False,indent=2 if pretty else None)

def import_json(content: str,maximum_rows: int=5000) -> list[dict]:
    if len(content)>2_000_000: raise ValueError("Import file is too large")
    payload=json.loads(content)
    rows=payload.get("results") if isinstance(payload,dict) else None
    if not isinstance(rows,list) or len(rows)>maximum_rows: raise ValueError("Invalid race history export")
    clean=[]
    for row in rows:
        if not isinstance(row,dict): continue
        clean.append(clean_export_row(row))
    return clean
