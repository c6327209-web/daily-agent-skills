import sys,re
t=open(sys.argv[1],encoding='utf-8').read()
errs=[]
for s in ["成果","风险","下周"]:
    if s not in t: errs.append(f"缺栏: {s}")
for w in ["持续关注","继续跟进","充分沟通","积极推进","稳步推进","显著改善","明显拉升"]:
    if w in t: errs.append(f"空话: {w}")
for line in t.splitlines():
    if re.search(r"大幅|显著|明显提升",line) and not re.search(r"\d",line):
        errs.append(f"形容词无数字: {line.strip()[:40]}")
print("\n".join(errs) if errs else "OK"); sys.exit(1 if errs else 0)
