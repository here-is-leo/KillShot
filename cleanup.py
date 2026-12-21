
import argparse
import shutil
import sys
from pathlib import Path

# ─── قفل ایمنی: فقط sandbox را پاک می‌کنیم ───
PROJECT_ROOT = Path(__file__).resolve().parent
SANDBOX_ROOT = PROJECT_ROOT / "sandbox"


def _safety_check():
    """اطمینان از اینکه SANDBOX_ROOT واقعاً داخل پروژه است."""
    try:
        SANDBOX_ROOT.resolve().relative_to(PROJECT_ROOT.resolve())
    except ValueError:
        print(f"[CLEANUP] 🚫 مسیر sandbox مشکوک است: {SANDBOX_ROOT}", file=sys.stderr)
        sys.exit(1)


def _list_contents():
    if not SANDBOX_ROOT.exists():
        print(f"[CLEANUP] sandbox وجود ندارد: {SANDBOX_ROOT}")
        return []

    items = list(SANDBOX_ROOT.rglob("*"))
    files = [p for p in items if p.is_file()]
    dirs = [p for p in items if p.is_dir()]

    print(f"[CLEANUP] مسیر: {SANDBOX_ROOT}")
    print(f"[CLEANUP] {len(files)} فایل، {len(dirs)} پوشه")

    enc = [p for p in files if p.name.endswith(".enc")]
    if enc:
        print(f"[CLEANUP] ⚠️ {len(enc)} فایل رمزنگاری‌شده (.enc) پیدا شد:")
        for p in enc[:10]:
            print(f"          - {p.relative_to(SANDBOX_ROOT)}")
        if len(enc) > 10:
            print(f"          ... و {len(enc) - 10} مورد دیگر")

    key = SANDBOX_ROOT / "logs" / "key.bin"
    if key.exists():
        print(f"[CLEANUP] 🔑 کلید رمزنگاری موجود است: {key.relative_to(SANDBOX_ROOT)}")
        print(f"[CLEANUP]    ⚠️ اگر می‌خواهی قبل از پاکسازی رمزگشایی کنی:")
        print(f"[CLEANUP]    python -c \"from modules import ransom; ransom.decrypt_targets()\"")

    return files


def _do_cleanup():
    if not SANDBOX_ROOT.exists():
        print(f"[CLEANUP] sandbox وجود ندارد — کاری لازم نیست.")
        return

    shutil.rmtree(SANDBOX_ROOT)
    print(f"[CLEANUP] ✅ پاک شد: {SANDBOX_ROOT}")
    print(f"[CLEANUP] 🧹 همه‌ی آثار KillShot حذف شد.")


def main():
    parser = argparse.ArgumentParser(description="پاکسازی sandbox KillShot")
    parser.add_argument("--check", action="store_true",
                        help="فقط بررسی محتوا، بدون حذف")
    parser.add_argument("--yes", "-y", action="store_true",
                        help="بدون تأیید، پاک کن")
    args = parser.parse_args()

    _safety_check()
    files = _list_contents()

    if args.check:
        print("[CLEANUP] --check: هیچ فایلی حذف نشد.")
        return

    if not files:
        print("[CLEANUP] چیزی برای حذف نیست.")
        return

    if not args.yes:
        answer = input(f"[CLEANUP] {len(files)} فایل حذف شود؟ [y/N] ").strip().lower()
        if answer not in {"y", "yes"}:
            print("[CLEANUP] لغو شد.")
            return

    _do_cleanup()


if __name__ == "__main__":
    main()