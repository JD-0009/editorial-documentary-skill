#!/usr/bin/env python3
"""Validate structure of an editorial timeline; not a factual or quality audit."""
import argparse
import json
import math
from pathlib import Path

def validate(doc):
    errors = []
    if not isinstance(doc, dict):
        return ["Storyboard must be an object"]
    def number(v):
        return type(v) in (int, float) and math.isfinite(v)
    duration = doc.get("duration_seconds")
    if not number(duration) or duration <= 0:
        errors.append("duration_seconds must be a positive finite number")
    if not isinstance(doc.get("title"), str) or not doc["title"].strip():
        errors.append("title must be non-empty")
    if not isinstance(doc.get("aspect_ratio"), str) or doc["aspect_ratio"] not in {"9:16", "16:9", "1:1", "4:5"}:
        errors.append("aspect_ratio must be one of 9:16, 16:9, 1:1, 4:5")
    ledger = doc.get("sources")
    ids = set()
    if not isinstance(ledger, list):
        errors.append("sources must be a list")
    else:
        for i, source in enumerate(ledger, 1):
            if not isinstance(source, dict):
                errors.append(f"Source {i} must be an object")
                continue
            for key in ("id", "title", "url", "claim", "asset_rights"):
                if not isinstance(source.get(key), str) or not source[key].strip():
                    errors.append(f"Source {i}: missing {key}")
            sid = source.get("id")
            if isinstance(sid, str):
                if sid in ids:
                    errors.append(f"Source {i}: duplicate id")
                ids.add(sid)
    beats = doc.get("beats")
    if not isinstance(beats, list) or not beats:
        return errors + ["beats must be a non-empty list"]
    previous = 0.0
    for i, beat in enumerate(beats, 1):
        if not isinstance(beat, dict):
            errors.append(f"Beat {i} must be an object")
            continue
        start, end = beat.get("start"), beat.get("end")
        if not number(start) or not number(end) or start < 0 or end <= start:
            errors.append(f"Beat {i}: invalid start/end")
        else:
            if not math.isclose(start, previous, rel_tol=0, abs_tol=0.001):
                errors.append(f"Beat {i}: gap or overlap before start ({previous} -> {start})")
            previous = end
        for key in ("visual","reason","motion","transition","asset_rights"):
            if not isinstance(beat.get(key), str) or not beat[key].strip():
                errors.append(f"Beat {i}: missing {key}")
        if not isinstance(beat.get("narration"), str):
            errors.append(f"Beat {i}: narration must be a string (may be empty)")
        refs = beat.get("source_ids")
        if not isinstance(refs, list) or any(not isinstance(ref, str) for ref in refs):
            errors.append(f"Beat {i}: source_ids must be strings")
        elif any(ref not in ids for ref in refs):
            errors.append(f"Beat {i}: unknown source ID")
    if number(duration) and not math.isclose(previous, duration, rel_tol=0, abs_tol=0.001):
        errors.append("Final beat does not end at duration_seconds")
    return errors

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("storyboard", type=Path)
    args = p.parse_args()
    try:
        data = json.loads(args.storyboard.read_text(encoding="utf-8"))
        errors = validate(data)
    except (OSError, ValueError) as e:
        errors = [str(e)]
    for error in errors:
        print("ERROR:", error)
    if not errors:
        print("PASS: storyboard structure. Editorial, factual and rights review still required.")
    return bool(errors)

if __name__ == "__main__":
    raise SystemExit(main())
