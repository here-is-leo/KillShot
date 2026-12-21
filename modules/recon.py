"""
recon.py — شناسایی سیستم (T1082, T1033, T1016)

اطلاعات پایه‌ی سیستم را جمع‌آوری می‌کند و در sandbox/logs/recon.json ذخیره می‌کند.
هیچ تغییری در سیستم ایجاد نمی‌کند. فقط خواندن.
"""
import json
import os
import platform
import socket
from datetime import datetime
from pathlib import Path
from . import guard, logger

log = logger.get_logger("recon")


def collect() -> dict:
    """جمع‌آوری اطلاعات پایه‌ی سیستم."""
    guard.assert_lab()

    data = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "hostname": socket.gethostname(),
        "user": _safe_user(),
        "os": platform.system(),
        "os_release": platform.release(),
        "os_version": platform.version(),
        "architecture": platform.machine(),
        "python_version": platform.python_version(),
        "pid": os.getpid(),
        "cwd": os.getcwd(),
        "ip_local": _safe_local_ip(),
    }
    data.update(_system_metrics())  # CPU/RAM/Disk

    log.warning(
        f"Recon کامل شد: host={data['hostname']} user={data['user']} "
        f"os={data['os']} {data['os_release']}"
    )
    return data


def _safe_user() -> str:
    try:
        import getpass
        return getpass.getuser()
    except Exception:
        return os.environ.get("USER", os.environ.get("USERNAME", "unknown"))


def _safe_local_ip() -> str:
    try:
        return socket.gethostbyname(socket.gethostname())
    except Exception:
        return "unknown"


def _system_metrics() -> dict:
    """CPU / RAM / Disk — نیاز به psutil."""
    try:
        import psutil
        # disk_usage: روی ویندوز مسیر ران (مثلاً C:\) و روی لینوکس /
        disk_path = os.environ.get("SystemDrive", "/") + os.sep
        return {
            "cpu_percent": psutil.cpu_percent(interval=0.5),
            "memory_percent": psutil.virtual_memory().percent,
            "disk_usage_percent": psutil.disk_usage(disk_path).percent,
        }
    except Exception as e:
        log.info(f"psutil در دسترس نیست یا خطا: {e}")
        return {"cpu_percent": None, "memory_percent": None, "disk_usage_percent": None}


def save_to_file(data: dict, subpath: str = "logs/recon.json") -> Path:
    """ذخیره‌ی نتیجه در sandbox."""
    out = guard.safe_path(guard.SANDBOX_ROOT / subpath)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    log.info(f"ذخیره شد: {out}")
    return out


def run(save_to: str = "logs/recon.json") -> dict:
    """نقطه‌ی ورود ماژول Recon — برای run_lab.py"""
    data = collect()
    save_to_file(data, save_to)
    return data