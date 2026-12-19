#!/usr/bin/env python3
"""一鍵自動化流水線：測試 → 密鑰/私隱掃描 → 打包 zip → SHA-256 → manifest → 合併報告。"""
import hashlib, json, pathlib, re, subprocess, sys, zipfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
VERSION = (ROOT / "VERSION").read_text().strip()
SECRET_PATTERNS = [
    r"sk-[A-Za-z0-9]{20,}", r"ghp_[A-Za-z0-9]{20,}", r"github_pat_[A-Za-z0-9_]{20,}",
    r"AKIA[0-9A-Z]{16}", r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----",
    r"(?i)(api[_-]?key|password|secret)\s*[:=]\s*['\"][^'\"]{8,}['\"]",
]
INCLUDE = ["index.html", "README.md", "CHANGELOG.md", "LICENSE.md", "VERSION",
           "scripts/automate.py", "tests/test_static.py", ".github/workflows/build.yml"]
def main():
    print(f"== CCNA Interactive Academy v{VERSION} 流水線 ==")
    r = subprocess.run([sys.executable, str(ROOT / "tests/test_static.py")])
    if r.returncode:
        print("測試失敗，停止打包"); return 1
    hits = []
    for rel in INCLUDE:
        p = ROOT / rel
        if not p.exists():
            print(f"缺少檔案：{rel}"); return 1
        text = p.read_text(encoding="utf-8", errors="ignore")
        for pat in SECRET_PATTERNS:
            if re.search(pat, text):
                hits.append((rel, pat))
    if hits:
        print("密鑰/私隱掃描有疑慮，停止打包：", hits); return 1
    print("密鑰/私隱掃描：乾淨")
    DIST.mkdir(exist_ok=True)
    zpath = DIST / f"ccna-interactive-academy-v{VERSION}.zip"
    manifest = {"name": "ccna-interactive-academy", "version": VERSION, "files": []}
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in INCLUDE:
            data = (ROOT / rel).read_bytes()
            z.writestr(rel, data)
            manifest["files"].append({"path": rel, "size": len(data),
                                      "sha256": hashlib.sha256(data).hexdigest()})
    digest = hashlib.sha256(zpath.read_bytes()).hexdigest()
    manifest["zip"] = zpath.name; manifest["zip_sha256"] = digest
    (DIST / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2))
    print(f"打包完成：{zpath.name}（{zpath.stat().st_size} bytes）")
    print(f"SHA-256：{digest}")
    print(f"合併報告：v{VERSION} 測試通過、掃描乾淨、{len(INCLUDE)} 檔入包。")
    return 0
if __name__ == "__main__":
    sys.exit(main())
