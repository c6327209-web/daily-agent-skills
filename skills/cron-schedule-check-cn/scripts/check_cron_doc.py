import sys,re
t=open(sys.argv[1],encoding='utf-8').read()
errs=[]
for s in ["逐字段","触发","时区"]:
    if s not in t: errs.append(f"缺栏: {s}")
if "五段" not in t and "六段" not in t and "宏" not in t: errs.append("缺方言声明")
for w in ["直接上线","肯定没问题","不用确认"]:
    if w in t: errs.append(f"未核实断言: {w}")
print("\n".join(errs) if errs else "OK"); sys.exit(1 if errs else 0)
