"""replicator.py — خودتکثیری"""
import shutil
from pathlib import Path
from . import guard, logger

log = logger.get_logger("replicator")


def replicate_self(source: Path, rounds: int = 3):
    guard.assert_lab()
    source = guard.safe_path(source)
    target = guard.safe_path(guard.SANDBOX_ROOT / "target")
    target.mkdir(exist_ok=True)

    current = source
    for gen in range(1, rounds + 1):
        guard.safe_path(target)
        dest_dir = target / f"gen{gen}"
        dest_dir.mkdir(exist_ok=True)
        dest = dest_dir / f"replica_gen{gen}_{source.name}"
        if not dest.exists():
            shutil.copy2(current, dest)
            log.warning(f"نسل {gen}: کپی شد → {dest.name}")
        current = dest
    return current


def run(cfg: dict):
    """نقطه‌ی ورود ماژول Replicator — برای run_lab.py --module 6."""
    source = cfg.get("source")
    if source is None:
        candidate = guard.SANDBOX_ROOT / "self.py"
        if candidate.exists():
            source = candidate
        else:
            source = guard.PROJECT_ROOT / "run_lab.py"
    return replicate_self(Path(source), rounds=int(cfg.get("rounds", 3)))