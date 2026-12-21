"""تست رمزنگاری و رمزگشایی قابل‌بازگشت"""
from pathlib import Path
from modules import guard, ransom

def main():
    guard.assert_lab()
    target = guard.safe_path(guard.SANDBOX_ROOT / "target")
    target.mkdir(parents=True, exist_ok=True)

    # فایل تست
    test_file = target / "test.txt"
    test_file.write_text("test content 123", encoding="utf-8")
    print(f"[1] فایل ساخته شد: {test_file}")

    # رمزنگاری
    count, key = ransom.encrypt_targets()
    print(f"[2] {count} فایل رمز شد، کلید: {key}")

    enc = target / "test.txt.enc"
    print(f"[3] فایل رمز: {enc.exists()}  (باید True باشد)")
    print(f"[4] محتوای رمزشده: {enc.read_bytes()[:40]!r}")

    # رمزگشایی
    n = ransom.decrypt_targets()
    print(f"[5] {n} فایل رمزگشایی شد")
    print(f"[6] محتوای اصلی: {test_file.read_text(encoding='utf-8')!r}")
    print(f"[7] فایل .enc حذف شد: {not enc.exists()}")

    assert test_file.read_text(encoding="utf-8") == "test content 123"
    print("\n✅ تست ransom موفق بود.")

if __name__ == "__main__":
    main()