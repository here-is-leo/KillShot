# build/build_zipapp.py
import zipapp
from pathlib import Path
from modules import guard

def build():
    guard.assert_lab()
    root = guard.PROJECT_ROOT
    out = guard.SANDBOX_ROOT / "PyThreatLab_demo.zip"

    def filter_(p: Path) -> bool:
        s = str(p)
        return not any(x in s for x in [
            "sandbox", "__pycache__", ".git", ".pyc",
            "PyThreatLab_demo.zip", "PyThreatLab.zip",
            "lab_env",
        ])

    zipapp.create_archive(
        root, target=out,
        interpreter="/usr/bin/env python3",
        filter=filter_,
    )
    print(f"[BUILD] ساخته شد: {out}")
    print(f"[BUILD] اجرا: python {out}")

if __name__ == "__main__":
    build()