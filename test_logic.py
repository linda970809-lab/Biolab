import importlib.util
from pathlib import Path
p=Path(__file__).parent/"app.py"
spec=importlib.util.spec_from_file_location("biolab",p)
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
s=m.fresh("測試研究員")
for i,lv in enumerate(m.LEVELS):
    s["x"],s["y"]=lv["pos"]
    s,_,_=m.scan(s)
    assert s["collected"] and len(s["samples"])==i+1
    s,_,_=m.answer(s,lv["opts"][lv["a"]])
    assert s["answered"] and s["score"]==(i+1)*100
    s,_,_,_,_=m.next_stage(s)
assert s["done"] and s["score"]==500 and len(s["samples"])==5
print("PASS：五關收集、答題、計分、解鎖與最終結算")
