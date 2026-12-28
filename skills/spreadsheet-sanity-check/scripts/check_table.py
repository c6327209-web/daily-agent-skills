#!/usr/bin/env python3
import csv,sys,re,argparse
from collections import Counter
p=argparse.ArgumentParser(); p.add_argument("csv"); p.add_argument("--sum-col"); p.add_argument("--expect-total",type=float); p.add_argument("--id-cols",default=""); p.add_argument("--allow-negative",default="")
a=p.parse_args()
rows=list(csv.reader(open(a.csv,encoding="utf-8-sig",newline="")))
if not rows: print("EMPTY"); sys.exit(1)
head,body=rows[0],[r for r in rows[1:] if any(c.strip() for c in r)]
issues=0
dup=[r for r,c in Counter(tuple(r) for r in body).items() if c>1]
if dup: print(f"DUPLICATE_ROWS {len(dup)} kinds"); issues+=1
for j,h in enumerate(head):
    if h in a.id_cols.split(","): continue
    blanks=sum(1 for r in body if j>=len(r) or not r[j].strip())
    if blanks: print(f"BLANKS col={h} count={blanks}"); issues+=1
    dates=set()
    for r in body:
        v=r[j].strip() if j<len(r) else ""
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}",v): dates.add("iso")
        elif re.fullmatch(r"\d{1,2}/\d{1,2}/\d{4}",v): dates.add("slash")
        elif re.fullmatch(r"\d{4}年\d{1,2}月\d{1,2}日",v): dates.add("cn")
    if len(dates)>1: print(f"MIXED_DATE_FORMATS col={h} {sorted(dates)}"); issues+=1
if a.sum_col:
    if a.sum_col not in head: print("SUM_COL_NOT_FOUND"); sys.exit(1)
    j=head.index(a.sum_col); total=0.0; bad=[]
    for i,r in enumerate(body,2):
        raw=r[j].strip() if j<len(r) else ""
        if "," in raw or "¥" in raw or "￥" in raw: bad.append((i,raw+" (text-number)")); continue
        v=raw
        try: total+=float(v)
        except ValueError: bad.append((i,r[j] if j<len(r) else ""))
    print(f"SUM col={a.sum_col} total={total:.2f} non_numeric={bad}")
    vals=[]
    for i,r in enumerate(body,2):
        try: vals.append((i,float(r[j].strip())))
        except Exception: pass
    if a.sum_col not in a.allow_negative.split(","):
        negs=[x for x in vals if x[1]<0]
        if negs: print("NEGATIVE_VALUES",negs[:10]); issues+=1
    if len(vals)>=5:
        sv=sorted(v for _,v in vals); med=sv[len(sv)//2]
        if med>0:
            big=[x for x in vals if x[1]>10*med]
            if big: print("OUTLIER_VALUES >10x median",big[:10]); issues+=1
    if bad: issues+=1
    if a.expect_total is not None and abs(total-a.expect_total)>0.01:
        print(f"TOTAL_MISMATCH expect={a.expect_total} diff={total-a.expect_total:.2f}"); issues+=1
print(f"rows={len(body)} cols={len(head)} issues={issues}")
sys.exit(1 if issues else 0)
