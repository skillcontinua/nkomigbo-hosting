import json
import pathlib
import zipfile
import xml.etree.ElementTree as ET

BASE = pathlib.Path(r"C:\hosting\nkomigbo_hosting\subjects")
OUT = BASE / "_archive_review_preview.json"
MANIFESTS = [
    BASE / "_next_archive_manifest.json",
    BASE / "_manifest_igu_afo.json",
]

def read_docx_preview(path: pathlib.Path, limit: int = 400) -> str:
    with zipfile.ZipFile(path) as zf:
        xml_bytes = zf.read("word/document.xml")
    root = ET.fromstring(xml_bytes)
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    text = " ".join("".join(p.itertext()) for p in root.findall(".//w:p", ns))
    return " ".join(text.split())[:limit]

def read_odt_preview(path: pathlib.Path, limit: int = 400) -> str:
    with zipfile.ZipFile(path) as zf:
        xml_bytes = zf.read("content.xml")
    root = ET.fromstring(xml_bytes)
    text = " ".join("".join(el.itertext()) for el in root.iter())
    return " ".join(text.split())[:limit]

def read_preview(path: pathlib.Path) -> dict:
    ext = path.suffix.lower()
    try:
        if not path.exists():
            return {"status": "missing_on_disk", "preview": ""}
        if ext == ".txt":
            raw = path.read_text(encoding="utf-8", errors="replace")
            return {"status": "ok", "preview": " ".join(raw.split())[:400]}
        if ext == ".docx":
            return {"status": "ok", "preview": read_docx_preview(path)}
        if ext == ".odt":
            return {"status": "ok", "preview": read_odt_preview(path)}
        return {"status": "unsupported_ext", "preview": ""}
    except Exception as exc:
        return {"status": "error", "preview": str(exc)}

report = {"sources": []}
for mpath in MANIFESTS:
    if not mpath.exists():
        continue
    data = json.loads(mpath.read_text(encoding="utf-8"))
    src_dir = pathlib.Path(data["source_dir"])
    entries = []
    for item in data.get("files", []):
        fpath = src_dir / item["name"]
        info = read_preview(fpath)
        entries.append({**item, **info})
    report["sources"].append({
        "manifest": mpath.name,
        "source_dir": str(src_dir),
        "count": len(entries),
        "files": entries,
    })

OUT.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"Wrote {OUT} with {sum(s['count'] for s in report['sources'])} entries.")
