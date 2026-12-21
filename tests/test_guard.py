"""تست قفل‌های ایمنی guard.py"""
from modules import guard

def main():
    print("=== Test 1: safe_path blocks outside sandbox ===")
    paths = [
        r"C:\Windows\System32",
        r"C:\Users\lenovo",
        "/etc/passwd",
        "sandbox/target/ok.txt",
    ]
    for p in paths:
        try:
            r = guard.safe_path(p)
            print(f"  ALLOWED  : {p} -> {r}")
        except PermissionError as e:
            print(f"  BLOCKED  : {p}")

    print("\n=== Test 2: safe_host blocks non-localhost ===")
    for h in ["127.0.0.1", "localhost", "8.8.8.8", "example.com"]:
        try:
            r = guard.safe_host(h)
            print(f"  ALLOWED  : {h}")
        except PermissionError:
            print(f"  BLOCKED  : {h}")

if __name__ == "__main__":
    main()