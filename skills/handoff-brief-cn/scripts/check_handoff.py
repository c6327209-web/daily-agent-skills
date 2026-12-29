import sys,re
t=open(sys.argv[1],encoding='utf-8').read()
errs=[]
for s in ["目标","已完成","进行中","卡点","下一步"]:
    if s not in t: errs.append(f"缺栏: {s}")
done=t.split("已完成")[1].split("进行中")[0] if "已完成" in t and "进行中" in t else ""
for line in done.splitlines():
    line=line.strip("- ").strip()
    if len(line)>4 and not re.search(r"(/|https?://|#\d|证据|commit|编号|Pending|已核对)",line,re.I):
        errs.append(f"已完成缺证据: {line[:40]}")
for w in ["继续推进","基本搞定","差不多完成"]:
    if w in t: errs.append(f"空话: {w}")
if re.search(r"(sk-[A-Za-z0-9]{16,}|AKIA[0-9A-Z]{16})",t): errs.append("疑似密钥")
print("\n".join(errs) if errs else "OK"); sys.exit(1 if errs else 0)
