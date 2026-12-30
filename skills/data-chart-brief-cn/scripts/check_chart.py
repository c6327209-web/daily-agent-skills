import sys,re
t=open(sys.argv[1],encoding='utf-8').read()
errs=[]
for s in ["口径","异常","不能"]:
    if s not in t: errs.append(f"缺栏: {s}")
facts=t.split("图上事实")[1].split("异常")[0] if "图上事实" in t and "异常" in t else t
for w in ["导致","证明了","效果显著"]:
    if w in facts: errs.append(f"因果表述需依据: {w}")
if not re.search(r"\d",t): errs.append("无数字引用")
print("\n".join(errs) if errs else "OK"); sys.exit(1 if errs else 0)
