"""__main__.py — نقطه ورود زیپ‌اپ PyThreatLab"""
import sys

print("[ZIPAPP] من از داخل یک فایل ZIP اجرا شدم.")
print(f"[ZIPAPP] python {sys.version.split()[0]}")

# اجرای run_lab
import run_lab
run_lab.main()