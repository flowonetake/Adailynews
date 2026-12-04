import re
import akshare as ak

src = open("daily_intel.py", encoding="utf-8").read()
names = sorted(set(re.findall(r"\bak\.([a-z0-9_]+)\s*\(", src)))
print("akshare version:", ak.__version__)
for name in names:
    if hasattr(ak, name):
        print("OK      ", name)
        continue
    try:
        info = ak.renamed_info(name)
    except Exception as exc:
        info = f"renamed_info 不可用：{exc}"
    print("MISSING ", name, "->", info)
