# Author: Redha Ferdi | Brand: pinkred | 2026
"""Offline synthetic log normalization, correlation and report."""
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
import argparse, csv, ipaddress, json, re

ROOT = Path(__file__).resolve().parents[1]
FIELDS = {"lab","event_id","timestamp","lab_bucket","source","host","user","source_ip","event_type","signal","message"}
TYPES = {"auth_failure","auth_success","account_created","privilege_change","powershell_alert","log_clear","dns_alert","malware_alert"}

def normalize(row):
    if not isinstance(row,dict) or set(row)!=FIELDS:
        raise ValueError("Invalid event schema")
    if any(not isinstance(v,str) or not v.strip() or len(v)>1000 for v in row.values()):
        raise ValueError("Invalid blank, non-string or oversized event field")
    if row["lab"]!="pinkred" or row["event_type"] not in TYPES or row["signal"] not in {"normal","review"}:
        raise ValueError("Invalid lab, type or signal")
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,80}",row["event_id"]):
        raise ValueError("Invalid event ID")
    ts=datetime.fromisoformat(row["timestamp"].replace("Z","+00:00"))
    if ts.tzinfo is None:raise ValueError("Timestamp must have timezone")
    ts=ts.astimezone(timezone.utc)
    ip=str(ipaddress.ip_address(row["source_ip"]))
    bucket=str(int(ts.timestamp())//300*300)
    if row["lab_bucket"]!=bucket:raise ValueError("Invalid lab_bucket; normalize before import")
    return dict(row,timestamp=ts.isoformat().replace("+00:00","Z"),source_ip=ip)

def load_events(path):
    path=Path(path)
    if path.stat().st_size>10_000_000:raise ValueError("Input file too large (10 MB max)")
    with path.open(encoding="utf-8-sig",newline="") as f:
        if path.suffix.lower()==".csv":
            reader=csv.DictReader(f)
            if set(reader.fieldnames or [])!=FIELDS or len(reader.fieldnames or [])!=len(FIELDS):
                raise ValueError("Invalid CSV header")
            raw=list(reader)
        elif path.suffix.lower()==".jsonl":raw=[json.loads(line) for line in f if line.strip()]
        elif path.suffix.lower()==".json":raw=json.load(f)
        else:raise ValueError("Use CSV, JSON array or JSONL")
    if not isinstance(raw,list) or len(raw)>10000:raise ValueError("Expected max 10,000 events")
    events=[normalize(r) for r in raw]
    if len({r["event_id"] for r in events})!=len(events):raise ValueError("Duplicate event ID")
    return sorted(events,key=lambda e:(datetime.fromisoformat(e["timestamp"].replace("Z","+00:00")),e["event_id"]))

def analyze(events):
    rules=json.loads((ROOT/"detection-rules/catalog.json").read_text(encoding="utf-8"))
    by_kind={r["event_type"]:r for r in rules if r["id"]!="PR-001"}
    alerts=[]; groups=defaultdict(list)
    def emit(rule,items):
        alerts.append(dict(rule_id=rule["id"],title=rule["title"],severity=rule["severity"],mitre=rule["mitre"],
            timestamp=items[-1]["timestamp"],user=items[-1]["user"],source_ip=items[-1]["source_ip"],host=items[-1]["host"],
            source=items[-1]["source"],event_ids=[x["event_id"] for x in items],count=len(items),status="review_required",
            description=rule["logic"]))
    for e in events:
        if e["event_type"]=="auth_failure":
            groups[e["lab_bucket"],e["user"],e["source_ip"]].append(e)
        elif e["signal"]=="review":emit(by_kind[e["event_type"]],[e])
    for items in groups.values():
        if len(items)>=5:emit(rules[0],items)
    alerts.sort(key=lambda a:(a["timestamp"],a["rule_id"],a["source_ip"]))
    for i,a in enumerate(alerts,1):a["alert_id"]=f"AL-{i:04d}"
    return {"brand":"pinkred","author":"Redha Ferdi","version":"2.0.0","event_count":len(events),
        "alert_count":len(alerts),"severity_counts":dict(Counter(a["severity"] for a in alerts)),
        "source_counts":dict(Counter(e["source"] for e in events)),"alerts":alerts,"events":events,
        "actions_executed":False,"note":"Synthetic signals; alerts are not confirmed incidents."}

def main(argv=None):
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("input",type=Path,nargs="?",default=ROOT/"datasets/events.jsonl")
    cli.add_argument("--output",type=Path)
    a=cli.parse_args(argv)
    try:
        result=analyze(load_events(a.input))
        body=json.dumps(result,ensure_ascii=False,indent=2)
        if a.output:
            with a.output.open("x",encoding="utf-8") as o:o.write(body+"\n")
        else:print(body)
    except (OSError,ValueError,TypeError,csv.Error) as exc:cli.exit(2,f"Error: {exc}\n")
    return 0
if __name__=="__main__":raise SystemExit(main())
