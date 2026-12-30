import sys,re
t=open(sys.argv[1],encoding='utf-8').read()
errs=[]
for s in ["环境","复现","期望","实际","频率"]:
    if s not in t: errs.append(f"缺栏: {s}")
if not re.search(r"(^|\n)\s*1[.、)]",t): errs.append("复现步骤无编号")
if re.search(r"(sk-[A-Za-z0-9]{16,}|1[3-9]\d{9}|(10|192\.168|172\.(1[6-9]|2\d|3[01]))\.\d+\.\d+|eyJ[A-Za-z0-9_-]{10,}\.)",t): errs.append("疑似密钥或手机号未脱敏")
for w in ["快修","大问题","打不开了"]:
    if w in t and "模块" not in t: errs.append(f"标题空泛疑似: {w}")
print("\n".join(errs) if errs else "OK"); sys.exit(1 if errs else 0)
