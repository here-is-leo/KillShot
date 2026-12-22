"""
persist.py — شبیه‌سازی ماندگاری (T1547, T1053, T1543, T1546)
"""
import json
from datetime import datetime, timezone
from . import guard, logger

log = logger.get_logger("persist")

METHODS = {
    # Windows
    "registry_run": {
        "target": "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run",
        "technique": "T1547.001",
        "platform": "Windows",
    },
    "startup_folder": {
        "target": "%APPDATA%\\Microsoft\\Windows\\Start Menu\\Programs\\Startup",
        "technique": "T1547.001",
        "platform": "Windows",
    },
    "python_pth_hook": {
        "target": "site-packages\\KillShot.pth",
        "technique": "T1546",
        "platform": "Any",
    },
    "scheduled_task": {
        "target": "schtasks /create /tn KillShot /tr ...",
        "technique": "T1053.005",
        "platform": "Windows",
    },
    # Linux/macOS
    "cron_job": {
        "target": "/etc/cron.d/killshot",
        "technique": "T1053.003",
        "platform": "Linux",
    },
    "systemd_service": {
        "target": "/etc/systemd/system/killshot.service",
        "technique": "T1543.002",
        "platform": "Linux",
    },
    "launchd_agent": {
        "target": "~/Library/LaunchAgents/com.killshot.plist",
        "technique": "T1543.001",
        "platform": "macOS",
    },
    "bashrc_hook": {
        "target": "~/.bashrc",
        "technique": "T1546.004",
        "platform": "Linux",
    },
}


def simulate(method: str, verify: bool = True) -> dict:
    """شبیه‌سازی یک روش ماندگاری. هیچ تغییری روی سیستم واقعی نمی‌دهد."""
    guard.assert_lab()
    if method not in METHODS:
        raise ValueError(f"روش نامعتبر: {method}")

    info = METHODS[method]
    record = {
        "method": method,
        "technique": info["technique"],
        "platform": info["platform"],
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "would_target": info["target"],
        "verified": False,
        "note": "شبیه‌سازی — هیچ تغییری در سیستم واقعی اعمال نشد",
    }

    if verify:
        record["verified"] = _verify_simulation(method, info)

    log_file = guard.safe_path(guard.SANDBOX_ROOT / "logs" / "persistence.json")
    log_file.parent.mkdir(parents=True, exist_ok=True)
    existing = json.loads(log_file.read_text(encoding="utf-8")) if log_file.exists() else []
    existing.append(record)
    log_file.write_text(json.dumps(existing, indent=2, ensure_ascii=False), encoding="utf-8")

    log.warning(
        f"Persistence شبیه‌سازی شد: {method} → {info['target']} "
        f"[{info['technique']}] verified={record['verified']}"
    )
    return record


def _verify_simulation(method: str, info: dict) -> bool:
    """بررسی می‌کند آیا این روش روی پلتفرم فعلی «می‌توانست» کار کند."""
    import platform
    current = platform.system()
    target_platform = info["platform"]
    return target_platform in ("Any", current)


def simulate_all(methods: list | None = None) -> list:
    """شبیه‌سازی همه‌ی روش‌ها (یا لیست داده‌شده)."""
    if methods is None:
        methods = list(METHODS.keys())
    results = []
    for m in methods:
        guard._check_stop()
        try:
            results.append(simulate(m))
        except ValueError as e:
            log.error(f"روش نامعتبر {m}: {e}")
    return results


def run(cfg: dict) -> list:
    """نقطه‌ی ورود ماژول Persist."""
    methods = cfg.get("methods") or list(METHODS.keys())
    return simulate_all(methods)