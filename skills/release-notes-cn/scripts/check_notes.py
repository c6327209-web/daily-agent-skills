import sys,re
t=open(sys.argv[1],encoding='utf-8').read()
errs=[]
for s in ["新功能","修复","已知问题"]:
    if s not in t: errs.append(f"缺栏: {s}")
if not re.search(r"v?\d+\.\d+",t): errs.append("缺版本号")
for w in ["重构","若干 bug","若干bug","优化了逻辑"]:
    if w in t: errs.append(f"内部术语/空泛: {w}")
print("\n".join(errs) if errs else "OK"); sys.exit(1 if errs else 0)
