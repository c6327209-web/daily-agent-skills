import sys,re
t=open(sys.argv[1],encoding='utf-8').read()
errs=[]
for s in ["正常","边界","异常"]:
    if s not in t: errs.append(f"缺覆盖类: {s}")
for s in ["前置","预期","P0"]:
    if s not in t: errs.append(f"缺栏: {s}")
for w in ["系统正常处理","测试通过即可","应成功"]:
    if w in t: errs.append(f"预期空泛: {w}")
if not re.search(r"(^|\n)\s*1[.、)]",t): errs.append("步骤无编号")
print("\n".join(errs) if errs else "OK"); sys.exit(1 if errs else 0)
