#!/usr/bin/env python3
"""Search and index NASA NTRS public records; optional conservative full-text mirroring.

Default mode writes metadata JSON only. PDF mirroring is opt-in and requires:
PUBLIC distribution, DOCUMENT_AND_METADATA dissemination, PUBLIC_USE_PERMITTED
copyright determination, no EAR/ITAR flag, and no third-party content condition.
Inspect every document before reuse; metadata flags are not a substitute for
reviewing the PDF itself. Run redistribution sync at least weekly.
"""
import argparse, json, os, re, sys, time
from pathlib import Path
from urllib.parse import urljoin
import requests

BASE = "https://ntrs.nasa.gov/api/"
HEADERS = {"User-Agent": "NASA-Public-Research-Library/1.0 (metadata harvesting; respectful rate limits)"}
QUERIES = {
 "01_Robotics_and_Autonomous_Systems": [
  "robotics", "autonomous robot", "robot manipulator", "humanoid robotics",
  "robotic assembly", "planetary rover", "machine intelligence"
 ],
 "02_Engines_Combustion_and_Propulsion": [
  "gas turbine engine", "aircraft propulsion", "combustion", "hypersonic propulsion",
  "rocket engine", "engine diagnostics"
 ],
 "03_Aircraft_Aerodynamics_and_Flight_Systems": [
  "aircraft aerodynamics", "flight control", "aircraft structures",
  "electrified aircraft", "rotorcraft"
 ],
 "04_Automotive_Electric_Vehicles_and_Motors": [
  "automotive propulsion", "electric vehicle", "hybrid vehicle",
  "electric motor controller", "vehicle battery"
 ],
 "05_Materials_Elements_Alloys_and_Composites": [
  "titanium alloy", "aluminum lithium alloy", "nickel superalloy",
  "composite materials", "ceramic matrix composite", "additive manufacturing"
 ],
 "06_Light_Lasers_Optics_Photonics_and_LiDAR": [
  "laser optics", "photonics", "lidar", "fiber optics", "optoelectronics"
 ],
 "07_Sound_Acoustics_Vibration_and_Ultrasound": [
  "acoustics", "ultrasonic inspection", "ultrasound", "aeroacoustics",
  "vibration", "Lamb wave"
 ],
 "08_Magnetic_Electromagnetic_RF_and_Transmission": [
  "electromagnetic", "magnetic field", "antenna RF", "microwave",
  "wireless power transfer", "electromagnetic induction"
 ],
 "09_Manufacturing_Testing_and_NDE": [
  "nondestructive evaluation", "materials testing", "fatigue fracture",
  "composite manufacturing", "structural health monitoring"
 ],
 "10_Books_Handbooks_and_Historical_Reports": [
  "NASA handbook", "NASA technical manual", "engineering handbook",
  "historical technical report"
 ],
}

def request_json(path, params=None, method="GET", payload=None):
    url = urljoin(BASE, path)
    r = requests.request(method, url, params=params, json=payload, headers=HEADERS, timeout=60)
    if r.status_code == 429:
        raise RuntimeError("NTRS rate limit reached; stop and retry after the limit window.")
    r.raise_for_status()
    time.sleep(2.0)  # stay far below 500 requests / 15 minutes
    return r.json()

def rights_ok(record):
    cp = record.get("copyright") or {}
    ec = record.get("exportControl") or {}
    third_party = cp.get("thirdPartyContentCondition")
    return (
        record.get("distribution") == "PUBLIC"
        and record.get("disseminated") == "DOCUMENT_AND_METADATA"
        and cp.get("determinationType") == "PUBLIC_USE_PERMITTED"
        and (ec.get("ear") in (None, "NO"))
        and (ec.get("itar") in (None, "NO"))
        and third_party in (None, "NOT_SET", "NO")
    )

def clean(record):
    keep = ["id","title","abstract","authors","authorAffiliations","center","stiType",
            "stiTypeDetails","subjectCategories","distribution","disseminated",
            "copyright","exportControl","downloads","downloadsAvailable",
            "publicationDate","distributionDate","reportNumbers","otherReportNumbers",
            "keywords","fundingNumbers"]
    out = {k: record.get(k) for k in keep if k in record}
    out["citation_url"] = f"https://ntrs.nasa.gov/citations/{record.get('id')}"
    out["mirror_eligible_by_metadata"] = rights_ok(record)
    return out

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", default="NASA-Public-Research-Library")
    p.add_argument("--limit-per-query", type=int, default=50)
    p.add_argument("--download-permitted", action="store_true",
                   help="Opt in to downloading only records that pass conservative metadata filters.")
    args = p.parse_args()
    root = Path(args.out); root.mkdir(parents=True, exist_ok=True)
    manifest = []
    for folder, terms in QUERIES.items():
        (root/folder).mkdir(parents=True, exist_ok=True)
        for term in terms:
            body = {"q": term, "page": {"size": min(args.limit_per_query,100), "from": 0}}
            try:
                data = request_json("citations/search", method="POST", payload=body)
            except Exception as e:
                print(f"Search failed [{term}]: {e}", file=sys.stderr); continue
            for rec in data.get("results", []):
                item = clean(rec); item["search_term"] = term; item["folder"] = folder
                manifest.append(item)
                if args.download_permitted and item["mirror_eligible_by_metadata"]:
                    for d in rec.get("downloads", []):
                        if d.get("mimetype") != "application/pdf": continue
                        rel = (d.get("links") or {}).get("pdf") or (d.get("links") or {}).get("original")
                        if not rel: continue
                        dest = root/folder/f"{rec.get('id')}_{Path(d.get('name','document.pdf')).name}"
                        if dest.exists(): continue
                        url = urljoin(BASE, rel.lstrip("/"))
                        resp = requests.get(url, headers=HEADERS, timeout=120)
                        resp.raise_for_status()
                        if not resp.headers.get("content-type","").lower().startswith("application/pdf"):
                            print(f"Skipped non-PDF: {url}", file=sys.stderr); continue
                        dest.write_bytes(resp.content)
                # Do not exceed NASA's 500 requests / 15 min.
    unique = {}
    for item in manifest: unique[str(item.get("id"))] = item
    (root/"catalog").mkdir(exist_ok=True)
    (root/"catalog"/"ntrs_records.json").write_text(
        json.dumps(list(unique.values()), indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Indexed {len(unique)} unique records. Output: {root}")

if __name__ == "__main__":
    main()
