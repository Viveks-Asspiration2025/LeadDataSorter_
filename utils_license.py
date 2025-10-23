# utils_license.py
import os
import json
import uuid
import hashlib
from pathlib import Path
from datetime import date

APP_NAME = "LeadDataSorter"

def get_appdata_path():
    base = os.getenv('LOCALAPPDATA') or os.path.expanduser("~/.config")
    p = Path(base) / APP_NAME
    p.mkdir(parents=True, exist_ok=True)
    return p

def license_file_path():
    return get_appdata_path() / "license_info.json"

def machine_fingerprint():
    """
    Basic fingerprint derived from MAC address hashed.
    (Used for future binding; harmless for trial.)
    """
    try:
        node = uuid.getnode()
        mac = ':'.join(("%012X" % node)[i:i+2] for i in range(0, 12, 2))
        return hashlib.sha256(mac.encode('utf-8')).hexdigest()
    except Exception:
        return hashlib.sha256(str(uuid.uuid4()).encode('utf-8')).hexdigest()

def load_license():
    p = license_file_path()
    if not p.exists():
        # initial structure
        return {"usage": {}, "status": "trial", "fp": machine_fingerprint()}
    try:
        return json.load(open(p, "r", encoding="utf-8"))
    except Exception:
        return {"usage": {}, "status": "trial", "fp": machine_fingerprint()}

def save_license(data):
    p = license_file_path()
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def today_iso():
    return date.today().isoformat()
