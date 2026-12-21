"""persist.py — شبیه‌سازی ماندگاری"""
import json
from datetime import datetime
from . import guard, logger

log = logger.get_logger("persist")

METHODS = {
    "registry_run":     "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run",
    "startup_folder":   "%APPDATA%\\Microsoft\\Windows\\Start Menu\\Programs\\Startup",
    "python_pth_hook":  "site-packages\\KillShot.pth",
}


def simulate(method: str):
    guard.assert_lab()
    if method not in METHODS:
        raise ValueError(f"روش نامعتبر: {method}")

    record = {
        "method": method,
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "would_target": METHODS[method],
        "note": "شبیه‌سازی — هیچ تغییری در سیستم واقعی اعمال نشد",
    }

    log_file = guard.safe_path(guard.SANDBOX_ROOT / "logs" / "persistence.json")
    log_file.parent.mkdir(parents=True, exist_ok=True)
    existing = json.loads(log_file.read_text(encoding="utf-8")) if log_file.exists() else []
    existing.append(record)
    log_file.write_text(json.dumps(existing, indent=2, ensure_ascii=False), encoding="utf-8")

    log.warning(f"Persistence شبیه‌سازی شد: {method} → {METHODS[method]}")
    return record


def run(cfg: dict):
    """نقطه‌ی ورود ماژول Persist — برای run_lab.py --module 4."""
    methods = cfg.get("methods") or list(METHODS.keys())
    results = []
    for m in methods:
        guard._check_stop()
        results.append(simulate(m))
    return results