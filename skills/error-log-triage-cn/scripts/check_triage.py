import sys,re
t=open(sys.argv[1],encoding='utf-8').read()
errs=[]
for s in ["首个异常","时间线","影响范围","止血","根因假设"]:
    if s not in t: errs.append(f"缺栏: {s}")
if not re.search(r"\d{1,2}:\d{2}(:\d{2})?",t): errs.append("缺时间戳引用")
for w in ["根因就是","肯定是","一定是","应该不大"]:
    if w in t: errs.append(f"未验证断言: {w}")
print("\n".join(errs) if errs else "OK"); sys.exit(1 if errs else 0)
