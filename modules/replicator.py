"""
replicator.py — خودتکثیری (T1027, T1546)
"""
import hashlib
import shutil
from datetime import datetime, timezone
from pathlib import Path
from . import guard, logger

log = logger.get_logger("replicator")


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()[:16]


def replicate_self(source: Path, rounds: int = 3,
                   strategy: str = "generation",
                   mutate: bool = False) -> dict:
    """
    کپی زنجیره‌ای در sandbox/target.
    - strategy: "generation" (پوشه‌ی per-generation) یا "flat" (همه در target)
    - mutate: اگر True، یک کامنت به هر کپی اضافه می‌کند (شبیه‌سازی polymorphism)
    """
    guard.assert_lab()
    source = guard.safe_path(source)
    target = guard.safe_path(guard.SANDBOX_ROOT / "target")
    target.mkdir(exist_ok=True)

    manifest = {
        "source": str(source),
        "source_hash": _sha256(source),
        "strategy": strategy,
        "mutate": mutate,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "generations": [],
    }

    current = source
    for gen in range(1, rounds + 1):
        guard._check_stop()
        guard.safe_path(target)

        if strategy == "generation":
            dest_dir = target / f"gen{gen}"
        elif strategy == "flat":
            dest_dir = target
        else:
            raise ValueError(f"strategy نامعتبر: {strategy}")

        dest_dir.mkdir(exist_ok=True)
        dest = dest_dir / f"replica_gen{gen}_{source.name}"

        if not dest.exists():
            if mutate:
                _copy_with_mutation(current, dest, gen)
            else:
                shutil.copy2(current, dest)

            manifest["generations"].append({
                "gen": gen,
                "path": str(dest.relative_to(target)),
                "hash": _sha256(dest),
                "size": dest.stat().st_size,
            })
            log.warning(f"نسل {gen}: کپی شد → {dest.name}")
        else:
            log.info(f"نسل {gen}: موجود است → {dest.name}")

        current = dest

    # ذخیره‌ی manifest
    manifest_file = guard.safe_path(guard.SANDBOX_ROOT / "logs" / "replication.json")
    import json
    manifest_file.parent.mkdir(parents=True, exist_ok=True)
    manifest_file.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    return manifest


def _copy_with_mutation(src: Path, dst: Path, gen: int):
    """کپی با اضافه کردن یک کامنت mutation (شبیه‌سازی polymorphism)."""
    try:
        content = src.read_text(encoding="utf-8", errors="ignore")
        mutation = f"\n# [MUTATION gen={gen} ts={datetime.now().isoformat()}]\n"
        dst.write_text(content + mutation, encoding="utf-8")
    except Exception:
        # اگر فایل باینری بود، فقط کپی
        shutil.copy2(src, dst)


def run(cfg: dict) -> dict:
    source = cfg.get("source")
    if source is None:
        candidate = guard.SANDBOX_ROOT / "self.py"
        if candidate.exists():
            source = candidate
        else:
            source = guard.PROJECT_ROOT / "run_lab.py"
    return replicate_self(
        Path(source),
        rounds=int(cfg.get("rounds", 3)),
        strategy=cfg.get("strategy", "generation"),
        mutate=bool(cfg.get("mutate", False)),
    )