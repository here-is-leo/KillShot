"""
build_pyz.py — ساخت فایل اجرایی .pyz (ZIP که پایتون مستقیم اجرا می‌کند)

این اثبات همان ادعاست: پایتون فایل ZIP را بدون استخراج اجرا می‌کند.
"""
import shutil
import sys
import zipapp
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from modules import guard


PAYLOAD_MAIN = '''\
"""نقطه ورود فایل .pyz — وقتی ZIP اجرا می‌شود این اجرا می‌شود."""
import os, sys
print("[PYZ] من یک فایل ZIP هستم که پایتون مستقیم اجرا کرد!")
print(f"[PYZ] cwd={os.getcwd()}")
if os.environ.get("PYMALSIM_LAB") != "safe":
    print("[PYZ] ⚠️ PYMALSIM_LAB=safe تنظیم نشده — خروج.")
    sys.exit(1)
print("[PYZ] ✅ قفل ایمنی تأیید شد. دمو قابل اجراست.")
'''


def build() -> Path:
    guard.assert_lab()
    payload_dir = guard.SANDBOX_ROOT / "payload_src"
    payload_dir.mkdir(exist_ok=True)
    (payload_dir / "__main__.py").write_text(PAYLOAD_MAIN, encoding="utf-8")

    out = guard.SANDBOX_ROOT / "demo_payload.pyz"
    zipapp.create_archive(payload_dir, target=out,
                          interpreter="/usr/bin/env python3")

    print(f"[BUILD] ✅ ساخته شد: {out}")
    print(f"[BUILD] اجرا:    python3 {out}")
    return out


if __name__ == "__main__":
    build()