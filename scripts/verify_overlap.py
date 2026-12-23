import json
import re
import urllib.request

OURANOS_URL = "https://raw.githubusercontent.com/mjsechrest2/ouranos-celestial-forensics/main/data/ouranos_v8_2_unified_registry.json"
IRIS_ROMAN_URL = "https://mjsechrest2.github.io/iris-jwst-gallery/roman_plates.json"

FLYWHEEL_GAIA_IDS = [
    "5589555964705650048",  # TIC 284736046 (Contested)
    "6833523216838630016",  # TIC 99363286 (Contested)
    "4302505002297183872",  # TIC 135674719 (Upheld)
    "579721530130028032",   # TYC 233-1711-1 (Upheld)
    "5614271783517764480",  # TIC 125891240 (Upheld)
    "3788606324138190848",  # TIC 53206761 (Refuted)
    "5511875670060788352",  # TIC 60080520 (Withdrawn)
    "5989301696392830592",  # TIC 254651979 (Withdrawn)
]
FLYWHEEL_PIDS = ["1020", "1089", "1062", "1061", "1084", "1060", "1023"]


def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ouranos-flywheel-verify/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    ouranos = fetch_json(OURANOS_URL)
    roman = fetch_json(IRIS_ROMAN_URL)
    entries = ouranos["entries"]
    ids = {str(e["source_id"]) for e in entries}
    hits = [sid for sid in FLYWHEEL_GAIA_IDS if sid in ids]
    print(f"OURANOS v8.2 registry entries: {len(entries)} | exact overlap: {len(hits)}/{len(FLYWHEEL_GAIA_IDS)}")
    if hits:
        print("Matched IDs:", hits)

    items = roman if isinstance(roman, list) else roman.get("plates", roman.get("items", []))
    pid_counts = {}
    for x in items:
        blob = json.dumps(x)
        found = set(re.findall(r"PID\s*(\d{4})", blob, re.I) + re.findall(r"/(\d{4})/", blob) + re.findall(r"_(\d{4})_", blob))
        for pid in found:
            pid_counts[pid] = pid_counts.get(pid, 0) + 1
    print(f"IRIS Roman WFI plates: {len(items)}")
    for pid in FLYWHEEL_PIDS:
        print(f"  PID {pid}: {pid_counts.get(pid, 0)} plates")


if __name__ == "__main__":
    main()
