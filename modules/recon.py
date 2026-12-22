"""
recon.py — شناسایی سیستم (T1082, T1033, T1016, T1018, T1057)

اطلاعات پایه + پیشرفته‌ی سیستم را جمع‌آوری می‌کند.
هیچ تغییری در سیستم ایجاد نمی‌کند. فقط خواندن.
"""
import json
import os
import platform
import socket
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from . import guard, logger

log = logger.get_logger("recon")


def collect() -> dict:
    """جمع‌آوری اطلاعات پایه + پیشرفته."""
    guard.assert_lab()

    data = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "hostname": socket.gethostname(),
        "fqdn": _safe_fqdn(),
        "user": _safe_user(),
        "user_privileges": _user_privileges(),
        "os": platform.system(),
        "os_release": platform.release(),
        "os_version": platform.version(),
        "architecture": platform.machine(),
        "processor": platform.processor(),
        "python_version": platform.python_version(),
        "pid": os.getpid(),
        "ppid": os.getppid(),
        "cwd": os.getcwd(),
        "executable": sys.executable,
        "boot_time": _boot_time(),
        "ip_local": _safe_local_ip(),
        "mac_address": _safe_mac(),
        "network_interfaces": _network_interfaces(),
        "environment_vars": _safe_env_vars(),
        "listening_ports": _listening_ports(),
        "running_processes": _running_processes(),
        "disk_usage": _disk_usage(),
        "users_logged_in": _users_logged_in(),
    }
    data.update(_system_metrics())

    log.warning(
        f"Recon کامل شد: host={data['hostname']} user={data['user']} "
        f"privs={data['user_privileges']} os={data['os']} {data['os_release']}"
    )
    return data


def _safe_user() -> str:
    try:
        import getpass
        return getpass.getuser()
    except Exception:
        return os.environ.get("USER", os.environ.get("USERNAME", "unknown"))


def _safe_fqdn() -> str:
    try:
        return socket.getfqdn()
    except Exception:
        return "unknown"


def _user_privileges() -> str:
    """آیا کاربر admin/root است؟"""
    try:
        if platform.system() == "Windows":
            import ctypes
            return "admin" if ctypes.windll.shell32.IsUserAnAdmin() else "user"
        else:
            return "root" if os.geteuid() == 0 else "user"
    except Exception:
        return "unknown"


def _safe_local_ip() -> str:
    try:
        return socket.gethostbyname(socket.gethostname())
    except Exception:
        return "unknown"


def _safe_mac() -> str:
    """MAC آدرس اولین اینترفیس."""
    try:
        import uuid
        return str(uuid.getnode())
    except Exception:
        return "unknown"


def _boot_time() -> str:
    try:
        import psutil
        return datetime.fromtimestamp(psutil.boot_time()).isoformat()
    except Exception:
        return "unknown"


def _network_interfaces() -> list:
    """لیست اینترفیس‌های شبکه (نام + IP + MAC)."""
    try:
        import psutil
        interfaces = {}
        for iface, addrs in psutil.net_if_addrs().items():
            info = {"addrs": []}
            for addr in addrs:
                info["addrs"].append({
                    "family": str(addr.family),
                    "address": addr.address,
                    "netmask": addr.netmask,
                })
            interfaces[iface] = info
        return [{"name": k, **v} for k, v in interfaces.items()]
    except Exception as e:
        log.info(f"network_interfaces error: {e}")
        return []


def _safe_env_vars() -> dict:
    """متغیرهای محیطی — فقط کلیدهای مهم (بدون secrets)."""
    interesting = [
        "PATH", "USER", "USERNAME", "HOME", "USERPROFILE",
        "COMPUTERNAME", "HOSTNAME", "SHELL", "LANG",
        "PWD", "TEMP", "TMP", "PYTHONPATH", "VIRTUAL_ENV",
    ]
    result = {}
    for k in interesting:
        if k in os.environ:
            result[k] = os.environ[k]
    return result


def _listening_ports() -> list:
    """پورت‌های listening (TCP + UDP)."""
    try:
        import psutil
        result = []
        for conn in psutil.net_connections(kind="inet"):
            if conn.status == "LISTEN":
                result.append({
                    "laddr": f"{conn.laddr.ip}:{conn.laddr.port}",
                    "pid": conn.pid,
                    "status": conn.status,
                })
        return result[:50]  # محدودیت
    except Exception as e:
        log.info(f"listening_ports error: {e}")
        return []


def _running_processes() -> list:
    """پروسه‌های در حال اجرا — فقط نام، PID، کاربر."""
    try:
        import psutil
        result = []
        for proc in psutil.process_iter(["pid", "name", "username"]):
            try:
                info = proc.info
                result.append({
                    "pid": info["pid"],
                    "name": info["name"],
                    "user": info["username"],
                })
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        return result[:100]
    except Exception as e:
        log.info(f"running_processes error: {e}")
        return []


def _disk_usage() -> list:
    """استفاده از دیسک برای همه‌ی پارتیشن‌ها."""
    try:
        import psutil
        result = []
        for part in psutil.disk_partitions():
            try:
                usage = psutil.disk_usage(part.mountpoint)
                result.append({
                    "device": part.device,
                    "mountpoint": part.mountpoint,
                    "fstype": part.fstype,
                    "total_gb": round(usage.total / (1024**3), 2),
                    "used_percent": usage.percent,
                })
            except (PermissionError, OSError):
                continue
        return result
    except Exception as e:
        log.info(f"disk_usage error: {e}")
        return []


def _users_logged_in() -> list:
    """کاربران لاگین‌شده."""
    try:
        import psutil
        return [u.name for u in psutil.users()]
    except Exception:
        return []


def _system_metrics() -> dict:
    """CPU / RAM / Disk."""
    try:
        import psutil
        disk_path = os.environ.get("SystemDrive", "/") + os.sep
        return {
            "cpu_percent": psutil.cpu_percent(interval=0.5),
            "cpu_count": psutil.cpu_count(),
            "memory_percent": psutil.virtual_memory().percent,
            "memory_total_gb": round(psutil.virtual_memory().total / (1024**3), 2),
            "disk_usage_percent": psutil.disk_usage(disk_path).percent,
        }
    except Exception as e:
        log.info(f"psutil error: {e}")
        return {
            "cpu_percent": None, "cpu_count": None,
            "memory_percent": None, "memory_total_gb": None,
            "disk_usage_percent": None,
        }


def save_to_file(data: dict, subpath: str = "logs/recon.json") -> Path:
    out = guard.safe_path(guard.SANDBOX_ROOT / subpath)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    log.info(f"ذخیره شد: {out}")
    return out


def run(save_to: str = "logs/recon.json") -> dict:
    data = collect()
    save_to_file(data, save_to)
    return data