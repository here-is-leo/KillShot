import yaml
from . import guard


def load_config() -> dict:
    guard.assert_lab()
    cfg_path = guard.PROJECT_ROOT / "config.yaml"

    if not cfg_path.is_file():
        raise FileNotFoundError("config.yaml not found")

    with cfg_path.open("r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)

    if not isinstance(cfg, dict):
        raise ValueError("Invalid configuration format")

    if not isinstance(cfg.get("modules"), dict):
        raise ValueError("Missing or invalid 'modules' section")

    return cfg


def module_enabled(cfg: dict, name: str) -> bool:
    modules = cfg.get("modules", {})
    module = modules.get(name, {})
    if not isinstance(module, dict):
        return False
    return bool(module.get("enabled", False))