import json
import csv
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATA_FILE = BASE / 'data.json'
OUT_DIR = BASE / 'exports'
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT = OUT_DIR / 'export_latest.csv'

with open(DATA_FILE, 'r', encoding='utf-8') as f:
    data = json.load(f)

records = data.get('records', {})
with open(OUT, 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['record_id','user_id','username','spec','date','time','ts','comment'])
    rid = 1
    for uid_str, recs in records.items():
        for r in recs:
            writer.writerow([
                rid,
                r.get('user_id', uid_str),
                r.get('username',''),
                r.get('spec',''),
                r.get('date',''),
                r.get('time',''),
                r.get('ts',''),
                r.get('comment','')
            ])
            rid += 1
print('Export written to', OUT)
