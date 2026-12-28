#!/usr/bin/env python3
import json,sys,re
from datetime import date
FAKE={"大家","相关同事","团队","所有人","待定","tbd","someone","team"}
def main():
    if len(sys.argv)<2: print("usage: check_actions.py actions.json"); return 2
    data=json.load(open(sys.argv[1],encoding="utf-8"))
    items=data if isinstance(data,list) else data.get("actions",[])
    bad=0
    for i,a in enumerate(items,1):
        for f in ("action","owner","quote"):
            if not str(a.get(f,"")).strip(): print(f"#{i} MISSING {f}"); bad+=1
        if not str(a.get("due") or "").strip() and not str(a.get("due_raw") or "").strip():
            print(f"#{i} MISSING due"); bad+=1
        if str(a.get("owner","")).strip().lower() in FAKE: print(f"#{i} FAKE_OWNER {a.get('owner')}"); bad+=1
        due=str(a.get("due","")).strip()
        if due and not re.fullmatch(r"\d{4}-\d{2}-\d{2}",due): print(f"#{i} RELATIVE_DUE {due} (confirm exact date)")
        elif due:
            try: date.fromisoformat(due)
            except ValueError: print(f"#{i} BAD_DATE {due}"); bad+=1
    print(f"checked {len(items)} actions, {bad} hard issues")
    return 1 if bad else 0
if __name__=="__main__": sys.exit(main())
