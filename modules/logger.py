"""logger.py — ثبت همه‌ی عملیات برای تحلیل بعدی"""
import logging
from . import guard

def get_logger(name: str) -> logging.Logger:
    log_dir = guard.assert_lab() / "logs"
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    logger.propagate = False

    if not logger.handlers:
        fh = logging.FileHandler(log_dir / f"{name}.log", encoding="utf-8")
        fmt = logging.Formatter(
            "%(asctime)s | %(levelname)-7s | %(name)-10s | %(message)s"
        )
        fh.setFormatter(fmt)
        logger.addHandler(fh)

        sh = logging.StreamHandler()
        sh.setFormatter(logging.Formatter("[%(name)s] %(message)s"))
        logger.addHandler(sh)

    return logger