"""Read-only archive continuity / structural audit; no network or publication."""
import argparse
import json
import re
from datetime import date, timedelta
from pathlib import Path
from gameintel.briefs import validate_issue

ROOT = Path(__file__).resolve().parents[1]

def audit(directory, end, days=3):
    if not 1 <= days <= 366:
        raise ValueError("days must be 1..366")
    directory = Path(directory)
    results, duplicates, seen = [], [], {}
    for offset in range(days-1, -1, -1):
        day = (end-timedelta(days=offset)).isoformat()
        path = directory/(day+".json")
        if not path.is_file():
            results.append({"date":day,"status":"missing"})
            continue
        try:
            doc = validate_issue(json.loads(path.read_text(encoding="utf-8")),day)
        except (ValueError, TypeError, KeyError, OSError) as exc:
            results.append({"date":day,"status":"invalid","error":str(exc)})
            continue
        items = doc["items"]
        counts = {m:0 for m in ("mini_game","casual_mobile","steam")}
        lengths, urls = [], set()
        for item in items:
            counts[item["market"]] += 1
            lengths.append(len(re.findall(r"[\u3400-\u9fff]",item["summary"])))
            urls.add(item["url"])
            if item["id"] in seen:
                duplicates.append({"id":item["id"],"first":seen[item["id"]],"repeated":day})
            else:
                seen[item["id"]] = day
        results.append({"date":day,"status":"valid","count":len(items),"markets":counts,
                        "summary_han_min":min(lengths,default=None),"summary_han_max":max(lengths,default=None),
                        "unique_source_urls":len(urls),"coverage":doc["coverage"]})
    valid = sum(row["status"]=="valid" for row in results)
    return {"days":results,"valid_days":valid,"nonempty_days":sum(row.get("count",0)>0 for row in results),
            "duplicate_event_ids":duplicates,"archive_gate_passed":valid==days and not duplicates,
            "limits":"Archive checks only. Facts, actual task runs and public Pages require separate verification."}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--end",type=date.fromisoformat,required=True)
    parser.add_argument("--days",type=int,default=3)
    parser.add_argument("--directory",type=Path,default=ROOT/"data/briefs")
    parser.add_argument("--strict",action="store_true")
    args=parser.parse_args()
    report=audit(args.directory,args.end,args.days)
    print(json.dumps(report,ensure_ascii=False,indent=2))
    if args.strict and not report["archive_gate_passed"]:
        raise SystemExit(1)

if __name__=="__main__":
    main()
