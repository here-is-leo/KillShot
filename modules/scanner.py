"""
scanner.py — پورت اسکن سندباکس‌شده (T1046, T1018)

فقط به hostهای مجاز (guard.safe_host) اسکن می‌کند.
"""
import socket
import json
from datetime import datetime, timezone
from . import guard, logger

log = logger.get_logger("scanner")

# پورت‌های رایج برای اسکن
COMMON_PORTS = {
    21: "ftp", 22: "ssh", 23: "telnet", 25: "smtp",
    53: "dns", 80: "http", 110: "pop3", 143: "imap",
    443: "https", 445: "smb", 3306: "mysql",
    3389: "rdp", 5432: "postgres", 5900: "vnc",
    6379: "redis", 8080: "http-alt", 8443: "https-alt",
}


def scan_port(host: str, port: int, timeout: float = 0.5) -> bool:
    """آیا پورت باز است؟"""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            result = s.connect_ex((host, port))
            return result == 0
    except Exception:
        return False


def scan_host(host: str, ports: list[int] | None = None,
              timeout: float = 0.5) -> dict:
    """اسکن یک host روی لیست پورت‌ها."""
    guard.assert_lab()
    host = guard.safe_host(host)

    if ports is None:
        ports = list(COMMON_PORTS.keys())

    open_ports = []
    for port in ports:
        guard._check_stop()
        if scan_port(host, port, timeout):
            open_ports.append({
                "port": port,
                "service": COMMON_PORTS.get(port, "unknown"),
            })

    result = {
        "host": host,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "scanned": len(ports),
        "open": open_ports,
    }
    log.warning(f"Scan {host}: {len(open_ports)}/{len(ports)} open")
    return result


def scan_targets(hosts: list[str], ports: list[int] | None = None) -> list:
    results = []
    for h in hosts:
        guard._check_stop()
        try:
            results.append(scan_host(h, ports=ports))
        except Exception as e:
            log.error(f"scan {h} failed: {e}")
    return results


def save_results(results: list, subpath: str = "logs/scan.json"):
    from pathlib import Path
    out = guard.safe_path(guard.SANDBOX_ROOT / subpath)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    log.info(f"ذخیره شد: {out}")
    return out


def run(cfg: dict) -> list:
    hosts = cfg.get("targets", ["127.0.0.1"])
    ports = cfg.get("ports")
    results = scan_targets(hosts, ports)
    save_results(results)
    return results