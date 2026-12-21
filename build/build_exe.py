"""
build_exe.py — بسته‌بندی اسکریپت پایتون به EXE با PyInstaller

این اثبات ادعای دوم است: کد پایتون می‌تواند در یک EXE جاسازی شود.
"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from modules import guard


HELLO_MAIN = '''\
print("[EXE] من یک اسکریپت پایتون هستم که در یک EXE جاسازی شده‌ام!")
print("[EXE] PyInstaller من را بسته‌بندی کرد — کاربر فقط EXE را اجرا کرد.")
'''


def build() -> Path:
    guard.assert_lab()
    entry = guard.SANDBOX_ROOT / "payload_src" / "hello_exe.py"
    entry.parent.mkdir(exist_ok=True)
    entry.write_text(HELLO_MAIN, encoding="utf-8")

    out_dir = guard.SANDBOX_ROOT / "exe_build"
    out_dir.mkdir(exist_ok=True)

    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--onefile", "--noconfirm",
        "--distpath", str(out_dir),
        "--workpath", str(out_dir / "work"),
        "--specpath", str(out_dir),
        str(entry),
    ]
    print(f"[BUILD] {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print("[BUILD] ❌ خطا:", result.stderr[-800:])
        return out_dir

    exe = out_dir / ("hello_exe.exe" if sys.platform == "win32" else "hello_exe")
    print(f"[BUILD] ✅ ساخته شد: {exe}")
    return exe


if __name__ == "__main__":
    build()