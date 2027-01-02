import sys,re
t=open(sys.argv[1],encoding='utf-8').read()
errs=[]
for s in ["方言","逐段拆解","应匹配","不应匹配","风险"]:
    if s not in t: errs.append(f"缺栏: {s}")
for w in ["放心用","没问题","肯定匹配","绝对没错"]:
    if w in t: errs.append(f"凭感觉断言: {w}")
print("\n".join(errs) if errs else "OK"); sys.exit(1 if errs else 0)
