import argparse
import os
import shutil
import sys

from modules import guard, config, loader


def _check_env():
    """پذیرش هر دو نام متغیر محیطی."""
    if (os.environ.get("lab") != "safe"
            and os.environ.get("PYMALSIM_LAB") != "safe"):
        print("❌ ابتدا: export lab=safe   (یا PYMALSIM_LAB=safe)")
        sys.exit(1)


def _run_module(code: str, cfg: dict, force: bool = False):
    """اجرای یک ماژول با dispatch درست بین امضاهای مختلف."""
    mod = loader.load(code)
    key = loader.cfg_key(code)
    mod_cfg = cfg["modules"].get(key, {})

    if not config.module_enabled(cfg, key) and not force:
        print(f"[!] ماژول '{key}' در config غیرفعال است "
              f"(با --force اجرا کن).")
        return

    if code == "1":
        # recon.run(save_to=...)
        mod.run(mod_cfg.get("save_to", "logs/recon.json"))
    else:
        # beacon / shell / persist / ransom / replicator: run(cfg)
        mod.run(mod_cfg)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--module", choices=["1", "2", "3", "4", "5", "6"],
                        help="کد ماژول (1-6)")
    parser.add_argument("--chain", action="store_true")
    parser.add_argument("--force", action="store_true",
                        help="اجرای ماژول غیرفعال (نادیده‌گرفتن enabled)")
    args = parser.parse_args()

    _check_env()

    sandbox = guard.assert_lab()
    cfg = config.load_config()

    print("=" * 62)
    print("  KillShot — Obfuscated Edition")
    print("=" * 62)
    print(f"  sandbox: {sandbox}\n")

    if args.chain:
        # زنجیره‌ی کامل — همه‌ی ماژول‌ها صرف‌نظر از enabled اجرا می‌شوند
        print("\n[1/6] 1...")
        rd = loader.load("1").run()

        print("\n[2/6] 2...")
        ok = loader.load("2").run(cfg["modules"][loader.cfg_key("2")], rd)
        if not ok:
            print("[!] listener روشن نیست.")
            return

        print("\n[3/6] 3...")
        loader.load("3").run(cfg["modules"][loader.cfg_key("3")])

        print("\n[4/6] 4...")
        m = loader.load("4")
        for method in cfg["modules"][loader.cfg_key("4")]["methods"]:
            m.simulate(method)

        print("\n[4.5/6] seeding...")
        sd = guard.SANDBOX_ROOT / "target"
        sd.mkdir(parents=True, exist_ok=True)
        (sd / "file1.txt").write_text("data 1", encoding="utf-8")
        (sd / "file2.txt").write_text("data 2", encoding="utf-8")
        (sd / "creds.txt").write_text("admin:1234", encoding="utf-8")
        print(f"    {len(list(sd.iterdir()))} files")

        p = guard.SANDBOX_ROOT / "self.py"
        shutil.copy2(guard.PROJECT_ROOT / "run_lab.py", p)

        print("\n[5/6] 5...")
        count, key = loader.load("5").run(cfg["modules"][loader.cfg_key("5")])
        print(f"    {count} files encrypted. key: {key}")

        print("\n[6/6] 6...")
        loader.load("6").replicate_self(
            p,
            rounds=cfg["modules"][loader.cfg_key("6")]["rounds"],
        )

        print("\n✅ done")
        return

    if args.module:
        _run_module(args.module, cfg, force=args.force)


if __name__ == "__main__":
    main()