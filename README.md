<div align="center">

# 🎯 Kill Shot

**A sandboxed adversary-simulation lab for cybersecurity education.**
**آزمایشگاه شبیه‌سازی تهدید در sandbox برای آموزش امنیت سایبری.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)]()
[![MITRE ATT&CK](https://img.shields.io/badge/MITRE-ATT%26CK-red)](https://attack.mitre.org/)
[![Status](https://img.shields.io/badge/Status-Educational%20Research-orange)]()

*Demonstrates real adversary techniques — **safely, reversibly, and only inside a sandbox**.*
*تکنیک‌های واقعی مهاجم را نشان می‌دهد — **ایمن، برگشت‌پذیر، و فقط داخل sandbox**.*

**🌐 Languages / زبان‌ها:** [English](#-english) · [فارسی](#-فارسی)

</div>

---

# 🇬🇧 English

## ⚠️ Disclaimer — Read First

> **Kill Shot is for EDUCATIONAL and AUTHORIZED RESEARCH use ONLY.**
>
> This project is a **sandboxed simulation framework**. It does **NOT** perform
> real malicious actions against any system. Every module operates inside an
> isolated `sandbox/` directory, and every effect is **fully reversible**.
>
> The techniques demonstrated here (reconnaissance, C2 beaconing, reverse shell,
> persistence, file encryption, self-replication) are **real MITRE ATT&CK
> techniques**. Using them against any system or network **without explicit
> written permission from the owner is illegal** and unethical.
>
> **You are solely responsible for how you use this code.**
> The author accepts **no responsibility** for misuse, damage, data loss,
> or legal consequences. If you are not sure whether you have permission —
> **you do not.**
>
> Intended environments: isolated VMs, disposable containers, dedicated lab
> networks, CTF ranges, and personal learning machines.

---

## 📖 Table of Contents (English)

- [What is Kill Shot?](#-what-is-kill-shot)
- [What Kill Shot is NOT](#-what-kill-shot-is-not)
- [MITRE ATT&CK Mapping](#-mitre-attck-mapping)
- [Architecture](#-architecture)
- [Safety Model](#-safety-model)
- [Requirements](#-requirements)
- [Installation](#-installation)
- [Quick Start](#-quick-start)
- [Module Reference](#-module-reference)
- [Configuration](#-configuration)
- [Repository Layout](#-repository-layout)
- [Sample Run](#-sample-run)
- [Cleanup & Recovery](#-cleanup--recovery)
- [Design Notes](#-design-notes)
- [Legal & Ethics](#-legal--ethics)
- [License](#-license)
- [Acknowledgments](#-acknowledgments)

---

## 🧩 What is Kill Shot?

**Kill Shot** is a modular Python framework that simulates the **full lifecycle
of an adversary campaign** — from initial reconnaissance to post-exploitation —
entirely inside a controlled sandbox.

It is built for:

- 🎓 **Students** learning offensive-security concepts safely
- 🛡️ **Blue-teamers** who want to understand attacker TTPs
- 🧪 **Researchers** prototyping adversary-simulation scenarios
- 🏆 **CTF / cyber-range** organizers building training exercises

Each module maps to a **MITRE ATT&CK technique** and produces a **reversible
artifact** inside `sandbox/` — no registry edits, no real startup hooks,
no irreversible encryption, no external network exfiltration.

**Key features:**

| Feature | Description |
|---|---|
| 🔒 **Sandboxed by design** | Every write resolves under `sandbox/` |
| 🔄 **Fully reversible** | Encryption is restored via `sandbox/logs/key.bin` |
| 🧩 **Modular** | 6 independent modules + chain orchestration |
| 🎭 **Obfuscated loader** | Base64 module map (T1027 demonstration) |
| 📡 **Local C2 listener** | Auto-detects beacon vs. shell on one port |
| 🧪 **Lab-safe** | Requires explicit `lab=safe` flag |

---

## 🚫 What Kill Shot is NOT

| ❌ It is **NOT** | ✅ It **IS** |
|---|---|
| A real malware builder | A **simulation** framework |
| A weaponized tool | An **educational** lab |
| A C2 server for real attackers | A **local listener** for demos |
| Irreversible ransomware | **Reversible** AES encryption |
| Persistent on your OS | **Simulated** persistence (logs only) |
| A network scanner for the internet | **Loopback / lab-network** only |

If you are looking for a real offensive tool, **this is not it** — and you
should not be looking for one.

---

## 🎯 MITRE ATT&CK Mapping

| Module | ATT&CK ID | Technique | Simulation |
|---|---|---|---|
| `recon` | **T1082** | System Information Discovery | Read-only host metrics |
| `recon` | **T1033** | System Owner/User Discovery | Current user info |
| `recon` | **T1016** | System Network Configuration Discovery | Local IP only |
| `beacon` | **T1071** | Application Layer Protocol | JSON check-in over TCP |
| `beacon` | **T1571** | Non-Standard Port | Configurable port (default 4444) |
| `shell` | **T1059.006** | Command and Scripting Interpreter: Python | Sandboxed reverse shell |
| `persist` | **T1547** | Boot or Logon Autostart Execution | **Simulated** — logs only |
| `ransom` | **T1486** | Data Encrypted for Impact | **Reversible** Fernet encryption |
| `replicator` | **T1027** | Obfuscated Files or Information | Base64 loader + self-copy |

> All techniques are demonstrated **inside `sandbox/`** and are **fully
> reversible** — see [Safety Model](#-safety-model).

---

## 🏗 Architecture

```
┌──────────────────────────────────────────────────────────────────┐
│                       c2_listener.py                             │
│  Auto-detects:  JSON beacon  │  interactive shell                │
│  Binds on 0.0.0.0:4444  (configurable)                           │
└────────────────────────────┬─────────────────────────────────────┘
                             │ TCP
┌────────────────────────────┴─────────────────────────────────────┐
│                         run_lab.py                               │
│  --module 1..6   │   --chain (full attack simulation)            │
└────────────────────────────┬─────────────────────────────────────┘
                             │
                     ┌───────┴───────┐
                     │  loader.py    │   base64-obfuscated module map
                     └───────┬───────┘
                             │
   ┌─────────────┬───────────┼───────────┬─────────────┬───────────┐
   │             │           │           │             │           │
┌──┴───┐    ┌────┴───┐   ┌───┴──┐   ┌────┴────┐   ┌────┴────┐  ┌───┴────┐
│recon │    │beacon  │   │shell │   │persist  │   │ransom   │  │replica-│
│(1)   │    │(2)     │   │(3)   │   │(4)      │   │(5)      │  │tor (6) │
└──┬───┘    └────┬───┘   └───┬──┘   └────┬────┘   └────┬────┘  └───┬────┘
   │             │           │           │             │           │
   └─────────────┴───────────┴─────┬─────┴─────────────┴───────────┘
                                   │
                          ┌────────┴────────┐
                          │   guard.py      │  safety layer
                          │   logger.py     │  structured logs
                          │   config.py     │  YAML config
                          └────────┬────────┘
                                   │
                          ┌────────┴────────┐
                          │    sandbox/     │  ← ALL writes happen here
                          │  ├─ logs/       │
                          │  └─ target/     │
                          └─────────────────┘
```

**Key design principle:** *Every module writes only to `sandbox/`.* Nothing
escapes the sandbox directory. The listener is only a local demo endpoint —
there is no internet exfiltration.

---

## 🛡 Safety Model

Kill Shot is designed to be **safe by construction**:

### 1. Sandbox containment
- All file operations resolve under `sandbox/` via `guard.safe_path()`.
- `shell` runs commands with `cwd` inside `sandbox/target/`.
- `ransom` encrypts **only** `sandbox/target/*` — never your real files.

### 2. Reversibility
- Encryption uses **Fernet (AES-128-CBC + HMAC)** with a key stored in
  `sandbox/logs/key.bin`.
- `ransom.decrypt_targets()` restores every file to its original content.
- `cleanup.py` removes everything and warns if encrypted files exist.

### 3. Simulated-only persistence
- `persist` **never** modifies the Windows registry, the Startup folder,
  or `site-packages`. It only **logs** what it *would* have done to
  `sandbox/logs/persistence.json`.

### 4. No external network activity
- `beacon` and `shell` connect **only** to the `host` in `config.yaml`
  (default `127.0.0.1`).
- There is no hardcoded C2, no domain generation, no exfiltration.

### 5. Environment guard
- `run_lab.py` requires an explicit lab flag (`lab=safe` or
  `PYMALSIM_LAB=safe`) before running.
- A `STOP` file mechanism is wired into every long-running loop.

### 6. Obfuscated loader (educational)
- `loader.py` maps module codes (`1`–`6`) to base64-encoded names.
- This demonstrates T1027 (obfuscation) without hiding real intent —
  the base64 strings are documented in code comments for transparency.

> ⚠️ **Note on the safety layer:** `guard.py` is a **compatibility layer**.
> It creates sandbox directories and provides hook points (`safe_path`,
> `safe_host`, `_check_stop`) for future hardening. In the current
> educational edition, some hooks are **no-ops** by design — this is
> documented so that students understand where real enforcement would go.

---

## 📋 Requirements

| Component | Version |
|---|---|
| Python | **3.10+** |
| `pyyaml` | latest |
| `cryptography` | latest |
| `psutil` | latest (optional — for CPU/RAM/Disk in `recon`) |

Supported platforms: **Windows 10/11**, **Linux**, **macOS**.

---

## ⚙️ Installation

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/KillShot.git
cd KillShot

# 2. (Recommended) create a virtual environment
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux / macOS:
source .venv/bin/activate

# 3. Install dependencies
pip install pyyaml cryptography psutil
```

### Verify installation

```bash
python --version              # should be 3.10+
python -c "import yaml, cryptography, psutil; print('OK')"
```

---

## 🚀 Quick Start

### Terminal 1 — Start the listener

```bash
python c2_listener.py --port 4444
```

You should see:

```
[C2] 🎧 Listener فعال روی 0.0.0.0:4444
[C2] منتظر beacon یا shell... (Ctrl+C برای خروج)
```

### Terminal 2 — Run the full attack chain

**Windows (CMD):**
```cmd
set lab=safe
python run_lab.py --chain
```

**Linux / macOS:**
```bash
export lab=safe
python run_lab.py --chain
```

**PowerShell:**
```powershell
$env:lab = "safe"
python run_lab.py --chain
```

The chain executes all six modules in sequence:

```
recon → beacon → shell → persist → seed → ransom → replicator
```

> The `shell` step blocks until you type `exit` in the **listener** terminal.
> Type a few commands (`whoami`, `dir`, `pwd`, `exit`) to interact with it.

### Running a single module

```bash
python run_lab.py --module 1 --force     # recon
python run_lab.py --module 2 --force     # beacon  (needs listener)
python run_lab.py --module 3             # shell   (needs listener, enabled by default)
python run_lab.py --module 4 --force     # persist
python run_lab.py --module 5 --force     # ransom
python run_lab.py --module 6 --force     # replicator
```

> `--force` bypasses `enabled: false` in `config.yaml`.

---

## 📚 Module Reference

### `1` — Reconnaissance (`recon.py`)
Collects read-only host information and writes it to
`sandbox/logs/recon.json`.

**Techniques:** T1082, T1033, T1016

```bash
python run_lab.py --module 1 --force
```

**Output fields:** `hostname`, `user`, `os`, `os_release`, `architecture`,
`python_version`, `pid`, `cwd`, `ip_local`, `cpu_percent`, `memory_percent`,
`disk_usage_percent`.

---

### `2` — Beacon (`beacon.py`)
Sends a JSON check-in to the C2 listener over TCP.

**Techniques:** T1071, T1571

```bash
python run_lab.py --module 2 --force
```

**Payload:**
```json
{
  "type": "beacon",
  "module": "KillShot",
  "data": { "hostname": "...", "user": "...", "os": "..." }
}
```

**Config:** `host`, `port`, `interval_sec`, `max_attempts`.

---

### `3` — Reverse Shell (`shell.py`)
Opens an interactive reverse shell whose working directory is
**locked inside `sandbox/target/`**.

**Technique:** T1059.006

```bash
python run_lab.py --module 3
```

**Allowed commands** (whitelist by default): `whoami`, `hostname`, `ls`,
`dir`, `pwd`, `cd`, `mkdir`, `rm`, `python`, `powershell`, `cmd`, `net`,
`tasklist`, `systeminfo`, and more.

**Blocked commands:** defined in `DEFAULT_BLOCKLIST` (empty by default).

**Config:** `host`, `port`, `allow_all_commands`, `allowed_commands`,
`dangerous_commands`, `timeout`.

---

### `4` — Persistence (`persist.py`)
**Simulates** three persistence methods and logs what *would* have happened.
**No real system changes are made.**

**Technique:** T1547

```bash
python run_lab.py --module 4 --force
```

**Methods:**
| Method | Simulated target |
|---|---|
| `registry_run` | `HKCU\...\CurrentVersion\Run` |
| `startup_folder` | `%APPDATA%\...\Startup` |
| `python_pth_hook` | `site-packages\KillShot.pth` |

**Output:** `sandbox/logs/persistence.json`.

---

### `5` — Ransomware Simulation (`ransom.py`)
Encrypts every file in `sandbox/target/` with **Fernet** (AES + HMAC) and
stores the key in `sandbox/logs/key.bin`. **Fully reversible.**

**Technique:** T1486

```bash
python run_lab.py --module 5 --force
```

**Decrypt:**
```bash
python -c "from modules import ransom; print(ransom.decrypt_targets())"
```

**Config:** `target_subdir`, `encrypt_key_path`.

---

### `6` — Self-Replication (`replicator.py`)
Copies a source file into `sandbox/target/gen1/`, `gen2/`, `gen3/`,
demonstrating self-replication **inside the sandbox only**.

**Technique:** T1027

```bash
python run_lab.py --module 6 --force
```

**Config:** `rounds`, `target_subdir`.

---

## 🔧 Configuration

All configuration lives in **`config.yaml`**:

```yaml
lab:
  sandbox_root: "sandbox"
  log_level: "INFO"
  stop_file: "STOP"

modules:
  recon:
    enabled: false
    save_to: "logs/recon.json"

  beacon:
    enabled: false
    host: "127.0.0.1"
    port: 4444
    interval_sec: 5
    max_attempts: 3

  shell:
    enabled: true
    host: "127.0.0.1"
    port: 4444
    allow_all_commands: true
    timeout: 60
    allowed_commands: []

  persist:
    enabled: false
    methods:
      - registry_run
      - startup_folder
      - python_pth_hook

  ransom:
    enabled: false
    target_subdir: "target"
    encrypt_key_path: "logs/key.bin"

  replicate:
    enabled: false
    rounds: 3
    target_subdir: "target"
```

### Enabling modules

By default, most modules are **disabled** (`enabled: false`). To run one:

- **Option A:** set `enabled: true` in `config.yaml`.
- **Option B:** pass `--force` to bypass the flag (e.g., `--module 2 --force`).
- **Option C:** run `--chain` — the full chain ignores `enabled` flags.

> `shell` is enabled by default because it's the demo centerpiece.

### Changing the C2 host

For a **single-machine demo**, keep `host: "127.0.0.1"`.

For a **two-machine lab** (e.g., Windows attacker + Linux listener):

1. Set `host` in `config.yaml` to the listener's IP (e.g., `192.168.1.42`).
2. Ensure the listener firewall allows the port.
3. Verify connectivity: `Test-NetConnection <ip> -Port 4444` (Windows).

---

## 📂 Repository Layout

```
KillShot/
├── run_lab.py              # main entry point (--module / --chain)
├── cleanup.py              # sandbox cleanup utility
├── c2_listener.py          # listener (beacon + interactive shell)
├── config.yaml             # module configuration
├── README.md
├── LICENSE
├── .gitignore
└── modules/
    ├── __init__.py
    ├── guard.py            # compatibility / safety hooks
    ├── config.py           # YAML loader + module_enabled
    ├── loader.py           # obfuscated module map (base64)
    ├── logger.py           # per-module file + console logger
    ├── recon.py            # T1082 / T1033 / T1016
    ├── beacon.py           # T1071 / T1571
    ├── shell.py            # T1059.006
    ├── persist.py          # T1547 (simulation only)
    ├── ransom.py           # T1486 (reversible)
    └── replicator.py       # T1027
```

> `sandbox/` is **created at runtime** and is gitignored.

---

## 🎬 Sample Run

```
==============================================================
  Kill Shot — Obfuscated Edition
==============================================================
  sandbox: C:\Users\you\Desktop\KillShot\sandbox

[1/6] 1...
[recon] Recon کامل شد: host=lab user=analyst os=Windows 11
[recon] ذخیره شد: ...\sandbox\logs\recon.json

[2/6] 2...
[beacon] تلاش 1/3...
[beacon] Beacon ارسال شد → 127.0.0.1:4444

[3/6] 3...
[shell] Reverse shell متصل شد به 127.0.0.1:4444
[shell] cwd=...\sandbox\target allow_all=True

[4/6] 4...
[persist] Persistence شبیه‌سازی شد: registry_run
[persist] Persistence شبیه‌سازی شد: startup_folder
[persist] Persistence شبیه‌سازی شد: python_pth_hook

[4.5/6] seeding... 3 files

[5/6] 5...
[ransom] کلید ساخته شد: ...\sandbox\logs\key.bin
[ransom] 🔒 3 فایل رمز شد (قابل بازگشت با کلید)

[6/6] 6...
[replicator] نسل 1: کپی شد → replica_gen1_self.py
[replicator] نسل 2: کپی شد → replica_gen2_self.py
[replicator] نسل 3: کپی شد → replica_gen3_self.py

✅ done
```

And on the listener side:

```
[C2] 🎧 Listener فعال روی 0.0.0.0:4444

[C2] 🔗 اتصال از 127.0.0.1:49812
[C2] 📩 beacon از ماژول KillShot
[C2]     host=lab user=analyst os=Windows

[C2] 🔗 اتصال از 127.0.0.1:49813
[C2] 🐚 Shell باز شد از 127.0.0.1:49813
[C2] دستور تایپ کن (whoami, ls, hostname, exit):

shell [C:\...\sandbox\target]> whoami
lab\analyst
shell [C:\...\sandbox\target]> exit
```

---

## 🧹 Cleanup & Recovery

### Restore encrypted files (if `ransom` ran)

```bash
python -c "from modules import ransom; print(ransom.decrypt_targets())"
```

Output:
```
🔓 3 فایل رمزگشایی شد
```

All `.enc` files in `sandbox/target/` are restored using
`sandbox/logs/key.bin`.

### Clean up the sandbox

```bash
# Preview only (no deletion)
python cleanup.py --check

# Interactive confirmation
python cleanup.py

# No confirmation
python cleanup.py --yes
```

`cleanup.py` will:
1. ✅ Remove everything under `sandbox/`
2. ⚠️ Warn if `.enc` files still exist (so you don't delete the key by accident)
3. 🔑 Show the path to `key.bin` if present

It **never** touches anything outside `sandbox/`.

---

## 🧠 Design Notes

### Why a "compatibility" `guard.py`?

Real lab frameworks enforce path/host restrictions in `guard.py`. In this
educational edition, `guard.py` is intentionally a thin compatibility layer
with **hook points** for future hardening:

```python
def safe_path(path): ...   # hook: enforce sandbox containment
def safe_host(host): ...   # hook: enforce loopback only
def _check_stop():   ...   # hook: honor STOP file
```

Students can implement real enforcement in `guard.py` and see the
difference immediately — this is part of the pedagogy.

### Why base64 in `loader.py`?

To demonstrate T1027 (obfuscation) without *actually* hiding intent.
The mapping is documented in comments, and the loader is only ~40 lines.

### Why loopback by default?

Because `127.0.0.1` makes the demo safe and self-contained. For
multi-machine demos (VM + host), set `host` in `config.yaml` to a
lab-network IP and ensure your firewall allows the port.

### Why a whitelist in `shell.py`?

Defense-in-depth: even inside the sandbox, `shell.py` allows only known
commands unless `allow_all_commands: true`. This shows the concept of
command allowlisting (a real defensive control) from the attacker's side.

---

## ⚖️ Legal & Ethics

Kill Shot is **dual-use** research software. The author believes
understanding attacker techniques is essential to defending against them —
but **only when done ethically and legally**.

### You **MAY** use Kill Shot:
- ✅ On your own machines and VMs
- ✅ In a dedicated, isolated lab network you control
- ✅ In a classroom or training environment with instructor permission
- ✅ In CTF / cyber-range exercises you are authorized to participate in
- ✅ For defensive research (e.g., testing detection rules against known TTPs)

### You **MAY NOT** use Kill Shot:
- ❌ Against any system you do not own or lack written permission to test
- ❌ On production networks, corporate systems, or shared infrastructure
- ❌ To cause harm, disruption, data loss, or unauthorized access
- ❌ To evade detection while conducting real attacks
- ❌ To distribute as a "real" malware toolkit

### Applicable laws (non-exhaustive)

- **USA:** Computer Fraud and Abuse Act (CFAA), 18 U.S.C. § 1030
- **UK:** Computer Misuse Act 1990
- **EU:** Directive 2013/40/EU on attacks against information systems
- **Iran:** Computer Crimes Law (قانون جرایم رایانه‌ای)

Ignorance of the law is **not** a defense.

---

## 📄 License

Released under the **MIT License** — see [LICENSE](LICENSE).

The MIT License includes a warranty disclaimer. By using Kill Shot, you
acknowledge that the software is provided **"as is"**, without warranty of
any kind, and that **you assume full responsibility** for its use.

---

## 🙏 Acknowledgments

- [MITRE ATT&CK®](https://attack.mitre.org/) — the public knowledge base
  that makes frameworks like this possible
- The defensive-security community — for teaching us that
  **understanding the attacker is the first step to stopping them**
- [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team) and
  [CALDERA](https://github.com/mitre/caldera) — for proving that safe,
  reproducible adversary simulation is both possible and valuable

---

<div align="center">

**Built for learning. Use it responsibly.**

*If you found this useful, ⭐ the repo — and go read the ATT&CK matrix.*

</div>

---

# 🇮🇷 فارسی

<div dir="rtl">

## ⚠️ سلب مسئولیت — اول این را بخوانید

> **Kill Shot فقط برای استفاده‌ی آموزشی و پژوهشی مجاز است.**
>
> این پروژه یک **چارچوب شبیه‌سازی در sandbox** است. هیچ اقدام مخربی روی
> هیچ سیستمی انجام **نمی‌دهد**. هر ماژول فقط داخل پوشه‌ی ایزوله‌ی
> `sandbox/` کار می‌کند و هر اثری **کاملاً برگشت‌پذیر** است.
>
> تکنیک‌هایی که اینجا نشان داده می‌شوند (شناسایی، beacon به C2، reverse shell،
> ماندگاری، رمزنگاری فایل، خودتکثیری) **تکنیک‌های واقعی MITRE ATT&CK** هستند.
> استفاده از آن‌ها علیه هر سیستم یا شبکه‌ای **بدون مجوز کتبی صریح از مالک،
> غیرقانونی و غیراخلاقی است**.
>
> **مسئولیت نحوه‌ی استفاده از این کد کاملاً بر عهده‌ی خود شماست.**
> نویسنده **هیچ مسئولیتی** در قبال سوءاستفاده، خسارت، از دست رفتن داده، یا
> پیامدهای قانونی نمی‌پذیرد. اگر مطمئن نیستید که مجوز دارید —
> **یعنی مجوز ندارید.**
>
> محیط‌های مورد نظر: VMهای ایزوله، کانتینرهای یکبارمصرف، شبکه‌های
> آزمایشگاهی اختصاصی، میدان‌های CTF، و ماشین‌های شخصی برای یادگیری.

---

## 📖 فهرست مطالب (فارسی)

- [Kill Shot چیست؟](#-kill-shot-چیست)
- [Kill Shot چه چیزی نیست](#-kill-shot-چه-چیزی-نیست)
- [نگاشت به MITRE ATT&CK](#-نگاشت-به-mitre-attck)
- [معماری](#-معماری)
- [مدل ایمنی](#-مدل-ایمنی)
- [پیش‌نیازها](#-پیش‌نیازها)
- [نصب](#-نصب)
- [شروع سریع](#-شروع-سریع)
- [مرجع ماژول‌ها](#-مرجع-ماژولها)
- [پیکربندی](#-پیکربندی)
- [ساختار مخزن](#-ساختار-مخزن)
- [نمونه‌ی اجرا](#-نمونهی-اجرا)
- [پاکسازی و بازیابی](#-پاکسازی-و-بازیابی)
- [یادداشت‌های طراحی](#-یادداشتهای-طراحی)
- [قانون و اخلاق](#-قانون-و-اخلاق)
- [لایسنس](#-لایسنس)
- [سپاسگزاری](#-سپاسگزاری)

---

## 🧩 Kill Shot چیست؟

**Kill Shot** یک چارچوب ماژولار پایتونی است که **کل چرخه‌ی حیات یک کمپین
مهاجم** را شبیه‌سازی می‌کند — از شناسایی اولیه تا پس از نفوذ — کاملاً
داخل یک sandbox کنترل‌شده.

برای این‌ها ساخته شده:

- 🎓 **دانشجوها** که می‌خواهند مفاهیم امنیت تهاجمی را ایمن یاد بگیرند
- 🛡️ **تیم آبی** که می‌خواهد TTPهای مهاجم را بفهمد
- 🧪 **پژوهشگرها** که سناریوهای شبیه‌سازی مهاجم را نمونه‌سازی می‌کنند
- 🏆 **برگزارکنندگان CTF / cyber-range** برای ساخت تمرین‌های آموزشی

هر ماژول به یک **تکنیک MITRE ATT&CK** نگاشت می‌شود و یک **آرتیفکت
برگشت‌پذیر** داخل `sandbox/` تولید می‌کند — بدون تغییر رجیستری، بدون
هوک واقعی استارتاپ، بدون رمزنگاری برگشت‌ناپذیر، بدون ارسال داده به بیرون.

**ویژگی‌های کلیدی:**

| ویژگی | توضیح |
|---|---|
| 🔒 **sandbox به‌صورت طراحی‌شده** | هر نوشتن فقط داخل `sandbox/` |
| 🔄 **کاملاً برگشت‌پذیر** | رمزگشایی با `sandbox/logs/key.bin` |
| 🧩 **ماژولار** | ۶ ماژول مستقل + ارکستراسیون chain |
| 🎭 **لودر مبهم‌سازی‌شده** | نگاشت base64 ماژول‌ها (نمایش T1027) |
| 📡 **listener محلی C2** | تشخیص خودکار beacon در برابر shell روی یک پورت |
| 🧪 **ایمن برای آزمایشگاه** | نیازمند پرچم صریح `lab=safe` |

---

## 🚫 Kill Shot چه چیزی نیست

| ❌ **نیست** | ✅ **هست** |
|---|---|
| سازنده‌ی بدافزار واقعی | چارچوب **شبیه‌سازی** |
| ابزار مسلح‌شده | آزمایشگاه **آموزشی** |
| سرور C2 برای مهاجم واقعی | **listener محلی** برای دمو |
| باج‌افزار برگشت‌ناپذیر | رمزنگاری AES **برگشت‌پذیر** |
| ماندگار روی سیستم‌عامل شما | ماندگاری **شبیه‌سازی‌شده** (فقط لاگ) |
| اسکنر شبکه‌ی اینترنت | فقط **loopback / شبکه‌ی آزمایشگاهی** |

اگر دنبال ابزار تهاجمی واقعی هستید، **این آن نیست** — و نباید دنبالش باشید.

---

## 🎯 نگاشت به MITRE ATT&CK

| ماژول | شناسه ATT&CK | تکنیک | شبیه‌سازی |
|---|---|---|---|
| `recon` | **T1082** | شناسایی اطلاعات سیستم | متریک‌های فقط‌خواندنی |
| `recon` | **T1033** | شناسایی کاربر/مالک سیستم | اطلاعات کاربر جاری |
| `recon` | **T1016** | شناسایی پیکربندی شبکه | فقط IP محلی |
| `beacon` | **T1071** | پروتکل لایه‌ی کاربرد | check-in JSON روی TCP |
| `beacon` | **T1571** | پورت غیراستاندارد | پورت قابل‌تنظیم (پیش‌فرض 4444) |
| `shell` | **T1059.006** | مفسر فرمان و اسکریپت: پایتون | reverse shell در sandbox |
| `persist` | **T1547** | اجرای خودکار در بوت/ورود | **شبیه‌سازی** — فقط لاگ |
| `ransom` | **T1486** | رمزنگاری داده برای اثر | رمزنگاری **برگشت‌پذیر** Fernet |
| `replicator` | **T1027** | فایل یا اطلاعات مبهم‌سازی‌شده | لودر base64 + خودکپی |

> همه‌ی تکنیک‌ها **داخل `sandbox/`** نمایش داده می‌شوند و **کاملاً
> برگشت‌پذیر** هستند — به بخش [مدل ایمنی](#-مدل-ایمنی) نگاه کنید.

---

## 🏗 معماری

```
┌──────────────────────────────────────────────────────────────────┐
│                       c2_listener.py                             │
│  تشخیص خودکار:  beacon JSON  │  shell تعاملی                     │
│  گوش دادن روی 0.0.0.0:4444  (قابل تنظیم)                         │
└────────────────────────────┬─────────────────────────────────────┘
                             │ TCP
┌────────────────────────────┴─────────────────────────────────────┐
│                         run_lab.py                               │
│  --module 1..6   │   --chain (شبیه‌سازی کامل حمله)                │
└────────────────────────────┬─────────────────────────────────────┘
                             │
                     ┌───────┴───────┐
                     │  loader.py    │   نگاشت ماژول base64
                     └───────┬───────┘
                             │
   ┌─────────────┬───────────┼───────────┬─────────────┬───────────┐
   │             │           │           │             │           │
┌──┴───┐    ┌────┴───┐   ┌───┴──┐   ┌────┴────┐   ┌────┴────┐  ┌───┴────┐
│recon │    │beacon  │   │shell │   │persist  │   │ransom   │  │replica-│
│(1)   │    │(2)     │   │(3)   │   │(4)      │   │(5)      │  │tor (6) │
└──┬───┘    └────┬───┘   └───┬──┘   └────┬────┘   └────┬────┘  └───┬────┘
   │             │           │           │             │           │
   └─────────────┴───────────┴─────┬─────┴─────────────┴───────────┘
                                   │
                          ┌────────┴────────┐
                          │   guard.py      │  لایه‌ی ایمنی
                          │   logger.py     │  لاگ ساخت‌یافته
                          │   config.py     │  پیکربندی YAML
                          └────────┬────────┘
                                   │
                          ┌────────┴────────┐
                          │    sandbox/     │  ← همه‌ی نوشتن‌ها اینجا
                          │  ├─ logs/       │
                          │  └─ target/     │
                          └─────────────────┘
```

**اصل طراحی کلیدی:** *هر ماژول فقط داخل `sandbox/` می‌نویسد.* هیچ‌چیز از
پوشه‌ی sandbox خارج نمی‌شود. listener فقط یک نقطه‌ی محلی برای دمو است —
هیچ ارسال داده‌ای به اینترنت وجود ندارد.

---

## 🛡 مدل ایمنی

Kill Shot به‌صورت **ایمن از اساس** طراحی شده:

### ۱. محدودسازی sandbox
- همه‌ی عملیات فایل زیر `sandbox/` حل می‌شوند (via `guard.safe_path()`).
- `shell` دستورها را با `cwd` داخل `sandbox/target/` اجرا می‌کند.
- `ransom` **فقط** `sandbox/target/*` را رمز می‌کند — هرگز فایل‌های واقعی شما را نه.

### ۲. برگشت‌پذیری
- رمزنگاری از **Fernet (AES-128-CBC + HMAC)** با کلید ذخیره‌شده در
  `sandbox/logs/key.bin` استفاده می‌کند.
- `ransom.decrypt_targets()` هر فایل را به محتوای اصلی برمی‌گرداند.
- `cleanup.py` همه‌چیز را پاک می‌کند و اگر فایل رمزنگاری‌شده وجود دارد هشدار می‌دهد.

### ۳. ماندگاری فقط شبیه‌سازی
- `persist` **هرگز** رجیستری ویندوز، پوشه‌ی Startup، یا `site-packages` را
  تغییر نمی‌دهد. فقط **لاگ** می‌کند که *چه می‌کرد* در `sandbox/logs/persistence.json`.

### ۴. بدون فعالیت شبکه‌ی بیرونی
- `beacon` و `shell` **فقط** به `host` در `config.yaml` وصل می‌شوند
  (پیش‌فرض `127.0.0.1`).
- هیچ C2 هاردکدشده، هیچ تولید دامنه، هیچ ارسال داده به بیرون.

### ۵. نگهبان محیط
- `run_lab.py` پرچم صریح آزمایشگاه (`lab=safe` یا `PYMALSIM_LAB=safe`)
  را قبل از اجرا لازم دارد.
- مکانیزم فایل `STOP` در همه‌ی حلقه‌های طولانی سیم‌کشی شده.

### ۶. لودر مبهم (آموزشی)
- `loader.py` کد ماژول‌ها (`1`–`6`) را به نام‌های base64 نگاشت می‌کند.
- این T1027 (مبهم‌سازی) را بدون پنهان کردن نیت واقعی نشان می‌دهد —
  رشته‌های base64 در کامنت‌های کد برای شفافیت مستند شده‌اند.

> ⚠️ **یادداشت درباره‌ی لایه‌ی ایمنی:** `guard.py` یک **لایه‌ی سازگاری**
> است. پوشه‌های sandbox را می‌سازد و نقاط هوک (`safe_path`، `safe_host`،
> `_check_stop`) برای سخت‌سازی آینده فراهم می‌کند. در نسخه‌ی آموزشی فعلی،
> برخی هوک‌ها **عمداً no-op** هستند — این مستند شده تا دانشجوها بفهمند
> اجرای واقعی محدودیت‌ها کجا باید قرار بگیرد.

---

## 📋 پیش‌نیازها

| مؤلفه | نسخه |
|---|---|
| Python | **3.10+** |
| `pyyaml` | آخرین نسخه |
| `cryptography` | آخرین نسخه |
| `psutil` | آخرین نسخه (اختیاری — برای CPU/RAM/Disk در `recon`) |

پلتفرم‌های پشتیبانی‌شده: **Windows 10/11**، **Linux**، **macOS**.

---

## ⚙️ نصب

```bash
# ۱. کلون مخزن
git clone https://github.com/<your-username>/KillShot.git
cd KillShot

# ۲. (توصیه‌شده) ساخت محیط مجازی
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux / macOS:
source .venv/bin/activate

# ۳. نصب وابستگی‌ها
pip install pyyaml cryptography psutil
```

### بررسی نصب

```bash
python --version              # باید 3.10+ باشد
python -c "import yaml, cryptography, psutil; print('OK')"
```

---

## 🚀 شروع سریع

### ترمینال ۱ — روشن کردن listener

```bash
python c2_listener.py --port 4444
```

باید ببینید:

```
[C2] 🎧 Listener فعال روی 0.0.0.0:4444
[C2] منتظر beacon یا shell... (Ctrl+C برای خروج)
```

### ترمینال ۲ — اجرای زنجیره‌ی کامل حمله

**Windows (CMD):**
```cmd
set lab=safe
python run_lab.py --chain
```

**Linux / macOS:**
```bash
export lab=safe
python run_lab.py --chain
```

**PowerShell:**
```powershell
$env:lab = "safe"
python run_lab.py --chain
```

زنجیره همه‌ی شش ماژول را به ترتیب اجرا می‌کند:

```
recon → beacon → shell → persist → seed → ransom → replicator
```

> مرحله‌ی `shell` بلاک می‌ماند تا در ترمینال **listener** دستور `exit` بزنید.
> چند دستور (`whoami`، `dir`، `pwd`، `exit`) تایپ کنید تا تعامل را ببینید.

### اجرای یک ماژول منفرد

```bash
python run_lab.py --module 1 --force     # recon
python run_lab.py --module 2 --force     # beacon  (نیازمند listener)
python run_lab.py --module 3             # shell   (نیازمند listener، پیش‌فرض فعال)
python run_lab.py --module 4 --force     # persist
python run_lab.py --module 5 --force     # ransom
python run_lab.py --module 6 --force     # replicator
```

> `--force` پرچم `enabled: false` در `config.yaml` را نادیده می‌گیرد.

---

## 📚 مرجع ماژول‌ها

### `۱` — شناسایی (`recon.py`)
اطلاعات فقط‌خواندنی سیستم را جمع می‌کند و در `sandbox/logs/recon.json`
ذخیره می‌کند.

**تکنیک‌ها:** T1082، T1033، T1016

```bash
python run_lab.py --module 1 --force
```

**فیلدهای خروجی:** `hostname`، `user`، `os`، `os_release`، `architecture`،
`python_version`، `pid`، `cwd`، `ip_local`، `cpu_percent`، `memory_percent`،
`disk_usage_percent`.

---

### `۲` — Beacon (`beacon.py`)
یک check-in JSON به listener C2 روی TCP می‌فرستد.

**تکنیک‌ها:** T1071، T1571

```bash
python run_lab.py --module 2 --force
```

**Payload:**
```json
{
  "type": "beacon",
  "module": "KillShot",
  "data": { "hostname": "...", "user": "...", "os": "..." }
}
```

**پیکربندی:** `host`، `port`، `interval_sec`، `max_attempts`.

---

### `۳` — Reverse Shell (`shell.py`)
یک shell معکوس تعاملی باز می‌کند که پوشه‌ی کاری‌اش **داخل
`sandbox/target/` قفل است**.

**تکنیک:** T1059.006

```bash
python run_lab.py --module 3
```

**دستورهای مجاز** (whitelist پیش‌فرض): `whoami`، `hostname`، `ls`،
`dir`، `pwd`، `cd`، `mkdir`، `rm`، `python`، `powershell`، `cmd`، `net`،
`tasklist`، `systeminfo` و بیشتر.

**دستورهای مسدود:** در `DEFAULT_BLOCKLIST` تعریف شده (پیش‌فرض خالی).

**پیکربندی:** `host`، `port`، `allow_all_commands`، `allowed_commands`،
`dangerous_commands`، `timeout`.

---

### `۴` — ماندگاری (`persist.py`)
سه روش ماندگاری را **شبیه‌سازی** می‌کند و لاگ می‌کند که *چه اتفاقی
می‌افتاد*. **هیچ تغییر واقعی روی سیستم اعمال نمی‌شود.**

**تکنیک:** T1547

```bash
python run_lab.py --module 4 --force
```

**روش‌ها:**
| روش | هدف شبیه‌سازی‌شده |
|---|---|
| `registry_run` | `HKCU\...\CurrentVersion\Run` |
| `startup_folder` | `%APPDATA%\...\Startup` |
| `python_pth_hook` | `site-packages\KillShot.pth` |

**خروجی:** `sandbox/logs/persistence.json`.

---

### `۵` — شبیه‌سازی باج‌افزار (`ransom.py`)
هر فایل در `sandbox/target/` را با **Fernet** (AES + HMAC) رمز می‌کند و
کلید را در `sandbox/logs/key.bin` ذخیره می‌کند. **کاملاً برگشت‌پذیر.**

**تکنیک:** T1486

```bash
python run_lab.py --module 5 --force
```

**رمزگشایی:**
```bash
python -c "from modules import ransom; print(ransom.decrypt_targets())"
```

**پیکربندی:** `target_subdir`، `encrypt_key_path`.

---

### `۶` — خودتکثیری (`replicator.py`)
یک فایل منبع را به `sandbox/target/gen1/`، `gen2/`، `gen3/` کپی می‌کند
و خودتکثیری را **فقط داخل sandbox** نشان می‌دهد.

**تکنیک:** T1027

```bash
python run_lab.py --module 6 --force
```

**پیکربندی:** `rounds`، `target_subdir`.

---

## 🔧 پیکربندی

همه‌ی پیکربندی در **`config.yaml`** است:

```yaml
lab:
  sandbox_root: "sandbox"
  log_level: "INFO"
  stop_file: "STOP"

modules:
  recon:
    enabled: false
    save_to: "logs/recon.json"

  beacon:
    enabled: false
    host: "127.0.0.1"
    port: 4444
    interval_sec: 5
    max_attempts: 3

  shell:
    enabled: true
    host: "127.0.0.1"
    port: 4444
    allow_all_commands: true
    timeout: 60
    allowed_commands: []

  persist:
    enabled: false
    methods:
      - registry_run
      - startup_folder
      - python_pth_hook

  ransom:
    enabled: false
    target_subdir: "target"
    encrypt_key_path: "logs/key.bin"

  replicate:
    enabled: false
    rounds: 3
    target_subdir: "target"
```

### فعال‌سازی ماژول‌ها

به‌طور پیش‌فرض، بیشتر ماژول‌ها **غیرفعال** هستند (`enabled: false`). برای اجرا:

- **گزینه A:** `enabled: true` را در `config.yaml` بگذارید.
- **گزینه B:** `--force` بدهید تا پرچم نادیده گرفته شود (مثلاً `--module 2 --force`).
- **گزینه C:** `--chain` اجرا کنید — زنجیره‌ی کامل پرچم‌های `enabled` را نادیده می‌گیرد.

> `shell` به‌طور پیش‌فرض فعال است چون ستون اصلی دمو است.

### تغییر host در C2

برای **دموی تک‌ماشینی**، `host: "127.0.0.1"` را نگه دارید.

برای **آزمایشگاه دوماشینی** (مثلاً Windows مهاجم + Linux listener):

۱. `host` را در `config.yaml` روی IP listener بگذارید (مثلاً `192.168.1.42`).
۲. مطمئن شوید فایروال listener پورت را باز می‌کند.
۳. اتصال را تست کنید: `Test-NetConnection <ip> -Port 4444` (Windows).

---

## 📂 ساختار مخزن

```
KillShot/
├── run_lab.py              # نقطه‌ی ورود اصلی (--module / --chain)
├── cleanup.py              # ابزار پاکسازی sandbox
├── c2_listener.py          # listener (beacon + shell تعاملی)
├── config.yaml             # پیکربندی ماژول‌ها
├── README.md
├── LICENSE
├── .gitignore
└── modules/
    ├── __init__.py
    ├── guard.py            # هوک‌های ایمنی / سازگاری
    ├── config.py           # بارگذاری YAML + module_enabled
    ├── loader.py           # نگاشت ماژول مبهم (base64)
    ├── logger.py           # لاگر فایل + کنسول به‌ازای هر ماژول
    ├── recon.py            # T1082 / T1033 / T1016
    ├── beacon.py           # T1071 / T1571
    ├── shell.py            # T1059.006
    ├── persist.py          # T1547 (فقط شبیه‌سازی)
    ├── ransom.py           # T1486 (برگشت‌پذیر)
    └── replicator.py       # T1027
```

> `sandbox/` در **زمان اجرا** ساخته می‌شود و در gitignore است.

---

## 🎬 نمونه‌ی اجرا

```
==============================================================
  Kill Shot — Obfuscated Edition
==============================================================
  sandbox: C:\Users\you\Desktop\KillShot\sandbox

[1/6] 1...
[recon] Recon کامل شد: host=lab user=analyst os=Windows 11
[recon] ذخیره شد: ...\sandbox\logs\recon.json

[2/6] 2...
[beacon] تلاش 1/3...
[beacon] Beacon ارسال شد → 127.0.0.1:4444

[3/6] 3...
[shell] Reverse shell متصل شد به 127.0.0.1:4444
[shell] cwd=...\sandbox\target allow_all=True

[4/6] 4...
[persist] Persistence شبیه‌سازی شد: registry_run
[persist] Persistence شبیه‌سازی شد: startup_folder
[persist] Persistence شبیه‌سازی شد: python_pth_hook

[4.5/6] seeding... 3 files

[5/6] 5...
[ransom] کلید ساخته شد: ...\sandbox\logs\key.bin
[ransom] 🔒 3 فایل رمز شد (قابل بازگشت با کلید)

[6/6] 6...
[replicator] نسل 1: کپی شد → replica_gen1_self.py
[replicator] نسل 2: کپی شد → replica_gen2_self.py
[replicator] نسل 3: کپی شد → replica_gen3_self.py

✅ done
```

و در سمت listener:

```
[C2] 🎧 Listener فعال روی 0.0.0.0:4444

[C2] 🔗 اتصال از 127.0.0.1:49812
[C2] 📩 beacon از ماژول KillShot
[C2]     host=lab user=analyst os=Windows

[C2] 🔗 اتصال از 127.0.0.1:49813
[C2] 🐚 Shell باز شد از 127.0.0.1:49813
[C2] دستور تایپ کن (whoami, ls, hostname, exit):

shell [C:\...\sandbox\target]> whoami
lab\analyst
shell [C:\...\sandbox\target]> exit
```

---

## 🧹 پاکسازی و بازیابی

### بازیابی فایل‌های رمزنگاری‌شده (اگر `ransom` اجرا شد)

```bash
python -c "from modules import ransom; print(ransom.decrypt_targets())"
```

خروجی:
```
🔓 3 فایل رمزگشایی شد
```

همه‌ی فایل‌های `.enc` در `sandbox/target/` با `sandbox/logs/key.bin`
بازگردانده می‌شوند.

### پاکسازی sandbox

```bash
# فقط بررسی (بدون حذف)
python cleanup.py --check

# تأیید تعاملی
python cleanup.py

# بدون تأیید
python cleanup.py --yes
```

`cleanup.py` این کارها را می‌کند:
۱. ✅ همه‌چیز زیر `sandbox/` را حذف می‌کند
۲. ⚠️ اگر فایل `.enc` هنوز هست هشدار می‌دهد (تا کلید را اتفاقی پاک نکنید)
۳. 🔑 مسیر `key.bin` را نشان می‌دهد اگر موجود باشد

**هرگز** چیزی بیرون `sandbox/` را دست نمی‌زند.

---

## 🧠 یادداشت‌های طراحی

### چرا `guard.py` «لایه‌ی سازگاری» است؟

چارچوب‌های آزمایشگاهی واقعی محدودیت مسیر/host را در `guard.py` اعمال
می‌کنند. در نسخه‌ی آموزشی فعلی، `guard.py` عمداً یک لایه‌ی نازک سازگاری
با **نقاط هوک** برای سخت‌سازی آینده است:

```python
def safe_path(path): ...   # هوک: اعمال محدودیت sandbox
def safe_host(host): ...   # هوک: اعمال فقط loopback
def _check_stop():   ...   # هوک: احترام به فایل STOP
```

دانشجوها می‌توانند اجرای واقعی محدودیت‌ها را در `guard.py` پیاده کنند
و تفاوت را فوراً ببینند — این بخشی از آموزش است.

### چرا base64 در `loader.py`؟

برای نمایش T1027 (مبهم‌سازی) بدون *واقعاً* پنهان کردن نیت.
نگاشت در کامنت‌ها مستند شده و لودر فقط ~۴۰ خط است.

### چرا پیش‌فرض loopback است؟

چون `127.0.0.1` دمو را ایمن و خودبسنده می‌کند. برای دموی چندماشینی
(VM + میزبان)، `host` را در `config.yaml` روی IP شبکه‌ی آزمایشگاهی
بگذارید و مطمئن شوید فایروال پورت را باز می‌کند.

### چرا whitelist در `shell.py`؟

دفاع در عمق: حتی داخل sandbox، `shell.py` فقط دستورهای شناخته‌شده را
اجازه می‌دهد مگر اینکه `allow_all_commands: true` باشد. این مفهوم
allowlisting فرمان (یک کنترل دفاعی واقعی) را از سمت مهاجم نشان می‌دهد.

---

## ⚖️ قانون و اخلاق

Kill Shot نرم‌افزار پژوهشی **dual-use** است. نویسنده باور دارد که
فهم تکنیک‌های مهاجم برای دفاع در برابر آن‌ها ضروری است — اما **فقط
وقتی اخلاقی و قانونی انجام شود**.

### **مجاز** هستید از Kill Shot استفاده کنید:
- ✅ روی ماشین‌ها و VMهای خودتان
- ✅ در یک شبکه‌ی آزمایشگاهی ایزوله‌ی اختصاصی که کنترل می‌کنید
- ✅ در کلاس یا محیط آموزشی با مجوز مربی
- ✅ در تمرین‌های CTF / cyber-range که مجاز به شرکت در آن‌ها هستید
- ✅ برای پژوهش دفاعی (مثلاً تست قوانین تشخیص در برابر TTPهای شناخته‌شده)

### **مجاز نیستید** از Kill Shot استفاده کنید:
- ❌ علیه هر سیستمی که مالک آن نیستید یا مجوز کتبی تست ندارید
- ❌ روی شبکه‌های تولیدی، سیستم‌های شرکتی، یا زیرساخت مشترک
- ❌ برای ایجاد آسیب، اختلال، از دست رفتن داده، یا دسترسی غیرمجاز
- ❌ برای فرار از تشخیص در حین انجام حملات واقعی
- ❌ برای توزیع به‌عنوان «جعبه‌ابزار بدافزار واقعی»

### قوانین قابل اعمال (غیرجامع)

- **آمریکا:** Computer Fraud and Abuse Act (CFAA)، 18 U.S.C. § 1030
- **بریتانیا:** Computer Misuse Act 1990
- **اتحادیه اروپا:** Directive 2013/40/EU درباره‌ی حملات به سیستم‌های اطلاعاتی
- **ایران:** قانون جرایم رایانه‌ای

جهل به قانون **عذر موجه نیست**.

---

## 📄 لایسنس

منتشرشده تحت **لایسنس MIT** — به [LICENSE](LICENSE) نگاه کنید.

لایسنس MIT شامل سلب مسئولیت گارانتی است. با استفاده از Kill Shot،
می‌پذیرید که نرم‌افزار **«همان‌گونه که هست»** بدون هیچ گارانتی ارائه
می‌شود و **مسئولیت کامل استفاده** بر عهده‌ی شماست.

---

## 🙏 سپاسگزاری

- [MITRE ATT&CK®](https://attack.mitre.org/) — پایگاه دانش عمومی که
  چارچوب‌هایی مثل این را ممکن می‌کند
- جامعه‌ی امنیت دفاعی — برای آموختن این‌که **فهم مهاجم اولین قدم برای
  متوقف کردن اوست**
- [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team) و
  [CALDERA](https://github.com/mitre/caldera) — برای اثبات این‌که
  شبیه‌سازی ایمن و بازتولیدپذیر مهاجم هم ممکن است هم ارزشمند

---

<div align="center">

**برای یادگیری ساخته شده. مسئولانه استفاده کنید.**

*اگر این پروژه را مفید یافتید، ⭐ بدهید — و بروید ماتریس ATT&CK را بخوانید.*

</div>

</div>

---

<div align="center">

**🌐 Languages / زبان‌ها:** [English](#-english) · [فارسی](#-فارسی)

**Made with ❤️ for the defensive-security community.**
**ساخته‌شده با ❤️ برای جامعه‌ی امنیت دفاعی.**

</div>
