"""아트핸즈 대시보드 백업 정리 스크립트.

사용법: python3 scripts/build_backup.py <덤프폴더> <저장할폴더>
덤프폴더: ArtifactData list(out_dir=...)로 받은 <컬렉션>/<문서id>.json 구조.
결과: <저장할폴더>/data/<컬렉션>.json (문서id → 내용), <저장할폴더>/아트핸즈_대시보드_백업.xlsx
"""
import json, sys, pathlib, datetime
from openpyxl import Workbook

SECRET = {"pinHash"}  # 대표 PIN 해시는 백업하지 않음
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
(out / "data").mkdir(parents=True, exist_ok=True)
wb = Workbook(); wb.remove(wb.active)
summary = []
for d in sorted(p for p in src.iterdir() if p.is_dir()):
    docs = {f.stem: json.loads(f.read_text(encoding="utf-8")) for f in sorted(d.glob("*.json"))}
    for v in docs.values():
        for k in SECRET: v.pop(k, None)
    (out / "data" / f"{d.name}.json").write_text(json.dumps(docs, ensure_ascii=False, indent=1), encoding="utf-8")
    summary.append((d.name, len(docs)))
    ws = wb.create_sheet(d.name[:31])
    cols = ["id"] + sorted({k for v in docs.values() for k in v})
    ws.append(cols)
    for i, v in docs.items():
        row = [i]
        for c in cols[1:]:
            x = v.get(c, "")
            if isinstance(x, (dict, list)): x = json.dumps(x, ensure_ascii=False)
            if isinstance(x, int) and c.endswith("At") and x > 10**12:
                x = datetime.datetime.fromtimestamp(x / 1000).strftime("%Y-%m-%d %H:%M")
            row.append(str(x)[:32000] if isinstance(x, str) else x)
        ws.append(row)
ws = wb.create_sheet("요약", 0); ws.append(["컬렉션", "문서 수"]); [ws.append(list(s)) for s in summary]
wb.save(out / "아트핸즈_대시보드_백업.xlsx")
print("\n".join(f"{n}: {c}" for n, c in summary))
