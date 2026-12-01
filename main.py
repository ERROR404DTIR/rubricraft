#!/usr/bin/env python3
"""Weighted rubric scorer with strict input validation."""
import argparse, json, sys
from pathlib import Path

def calculate(rubric, scores):
    criteria = rubric.get("criteria")
    if not isinstance(criteria, list) or not criteria:
        raise ValueError("rubric.criteria must be a non-empty list")
    names, total_weight, total = set(), 0.0, 0.0
    breakdown = []
    for item in criteria:
        name = str(item.get("name", "")).strip()
        weight, maximum = float(item.get("weight", 0)), float(item.get("max_score", 0))
        if not name or name.casefold() in names: raise ValueError("criterion names must be non-empty and unique")
        names.add(name.casefold())
        if weight <= 0 or maximum <= 0: raise ValueError(f"{name}: weight and max_score must be positive")
        if name not in scores: raise ValueError(f"missing score for {name}")
        score = float(scores[name])
        if score < 0 or score > maximum: raise ValueError(f"{name}: score must be between 0 and {maximum:g}")
        contribution = score / maximum * weight
        total_weight += weight
        total += contribution
        breakdown.append({"criterion":name,"score":score,"max_score":maximum,
                          "weight":weight,"contribution":contribution})
    extra = set(scores) - {x["criterion"] for x in breakdown}
    if extra: raise ValueError("unknown score keys: " + ", ".join(sorted(extra)))
    if abs(total_weight - 100.0) > 1e-6: raise ValueError(f"weights must total 100 (currently {total_weight:g})")
    return {"title":rubric.get("title","Untitled rubric"),"percentage":total,"breakdown":breakdown}

def main(argv=None):
    p=argparse.ArgumentParser(description="Score a weighted assessment rubric.")
    p.add_argument("rubric",type=Path); p.add_argument("scores",type=Path); p.add_argument("--json",action="store_true")
    a=p.parse_args(argv)
    try:
        rubric=json.loads(a.rubric.read_text(encoding="utf-8"))
        scores=json.loads(a.scores.read_text(encoding="utf-8"))
        result=calculate(rubric,scores)
        if a.json: print(json.dumps(result,indent=2))
        else:
            print(f"{result['title']}: {result['percentage']:.2f}%")
            for row in result["breakdown"]:
                print(f"  {row['criterion']}: {row['score']:g}/{row['max_score']:g} -> {row['contribution']:.2f}%")
        return 0
    except (OSError,UnicodeError,json.JSONDecodeError,TypeError,ValueError) as exc:
        print(f"error: {exc}",file=sys.stderr); return 2

if __name__=="__main__": raise SystemExit(main())
