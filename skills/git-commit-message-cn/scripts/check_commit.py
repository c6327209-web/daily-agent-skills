import sys,re
t=open(sys.argv[1],encoding='utf-8').read()
errs=[]
if not re.search(r"(feat|fix|docs|refactor|perf|test|chore|build|ci)(\([\w\-]+\))?:\s*\S+",t): errs.append("标题缺 type(scope): 格式")
for s in ["为什么","影响","验证"]:
    if s not in t: errs.append(f"正文缺: {s}")
for w in ["更新代码","修复问题","完美解决","大幅提升","修改了一些"]:
    if w in t: errs.append(f"空泛/夸大: {w}")
print("\n".join(errs) if errs else "OK"); sys.exit(1 if errs else 0)
