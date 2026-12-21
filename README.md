<!-- ═══════════════════════════════════════════════════════════════════
     KILL SHOT — README
     Animated header · typewriter tagline · bilingual (EN + FA)
     ═══════════════════════════════════════════════════════════════════ -->

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=200&section=header&text=KILL%20SHOT&fontSize=90&fontColor=ffffff&animation=fadeIn&fontAlignY=36&desc=Sandboxed%20Adversary%20Simulation%20Lab&descAlignY=58&descSize=20" />

<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=2800&pause=800&color=F75C03&center=true&vCenter=true&width=680&lines=Recon+%E2%86%92+Beacon+%E2%86%92+Shell+%E2%86%92+Persist+%E2%86%92+Ransom+%E2%86%92+Replicate;100%25+Sandboxed.+100%25+Reversible.;MITRE+ATT%26CK+Mapped.;Educational+%26+Research+Only." alt="Typing SVG" />
</a>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/MITRE-ATT%26CK-C0392B?style=for-the-badge" />
  <img src="https://img.shields.io/badge/License-MIT-2ECC71?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Educational-F39C12?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-2496ED?style=for-the-badge" />
</p>

<p align="center">
  <a href="#-english"><img src="https://img.shields.io/badge/🇬🇧_English-0D1117?style=for-the-badge" /></a>
  <a href="#-فارسی"><img src="https://img.shields.io/badge/🇮🇷_فارسی-0D1117?style=for-the-badge" /></a>
</p>

</div>

---

> ### ⚠️ Educational & Research Use Only
>
> **Kill Shot** is a **sandboxed simulation framework** — it does **NOT** perform
> real malicious actions. Every effect is **reversible** and stays **inside `sandbox/`**.
>
> Using these techniques against systems you do not own or lack **written permission**
> to test is **illegal and unethical**.
>
> **فقط برای آموزش و پژوهش.** هیچ اقدام مخربی انجام نمی‌شود. همه‌چیز برگشت‌پذیر و
> داخل `sandbox/` است. استفاده بدون مجوز کتبی **غیرقانونی** است.

---

<details open>
<summary><b>⌘ Open the terminal — click to expand</b></summary>

```console
kali@lab:~$ export lab=safe
kali@lab:~$ python run_lab.py --chain

┌──────────────────────────────────────────────────────────────┐
│  Kill Shot — Obfuscated Edition                              │
│  sandbox: /home/kali/KillShot/sandbox                        │
└──────────────────────────────────────────────────────────────┘

[1/6] recon    → host=lab user=analyst os=Windows 11
[2/6] beacon   → 127.0.0.1:4444   ✓  delivered
[3/6] shell    → connected   cwd=.../sandbox/target
[4/6] persist  → registry_run · startup_folder · python_pth_hook
[5/6] ransom   → 🔒 3 files encrypted  (reversible via key.bin)
[6/6] replic   → gen1 · gen2 · gen3

✅  done — full attack chain simulated in 12.4s
```

</details>

<details>
<summary><b>📡 Listener side — what the C2 sees</b></summary>

```console
kali@lab:~$ python c2_listener.py --port 4444
[C2] 🎧 Listener فعال روی 0.0.0.0:4444
[C2] منتظر beacon یا shell... (Ctrl+C برای خروج)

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

</details>

---

<!-- ═══════════════════════════════════════════════════════════════════
     🇬🇧  ENGLISH
     ═══════════════════════════════════════════════════════════════════ -->

# 🇬🇧 English

## 📖 Table of Contents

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
- [Legal & Ethics](#️-legal--ethics)
- [License](#-license)
- [Acknowledgments](#-acknowledgments)

---

## 🧩 What is Kill Shot?

**Kill Shot** is a modular Python framework that simulates the **full lifecycle
of an adversary campaign** — from initial reconnaissance to post-exploitation —
entirely inside a controlled sandbox.

Built for:

| 🎯 Audience | Why |
|---|---|
| 🎓 **Students** | Learn offensive-security concepts safely |
| 🛡️ **Blue-teamers** | Understand attacker TTPs to build detections |
| 🧪 **Researchers** | Prototype adversary-simulation scenarios |
| 🏆 **CTF / cyber-range** | Build reproducible training exercises |

Each module maps to a **MITRE ATT&CK technique** and produces a **reversible
artifact** inside `sandbox/` — no registry edits, no real startup hooks,
no irreversible encryption, no external network exfiltration.

### Key features

| Feature | Description |
|---|---|
| 🔒 **Sandboxed by design** | Every write resolves under `sandbox/` |
| 🔄 **Fully reversible** | Encryption restored via `sandbox/logs/key.bin` |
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
- Demonstrates T1027 (obfuscation) without hiding real intent —
  the base64 strings are documented in code comments for transparency.

> ⚠️ **Note on the safety layer:** `guard.py` is a **compatibility layer**.
> It creates sandbox directories and provides hook points (`safe_path`,
> `safe_host`, `_check_stop`) for future hardening. In the current
> educational edition, some hooks are **no-ops** by design — documented so
> students understand where real enforcement would go.

---

## 📋 Requirements

| Component | Version |
|---|---|
| Python | **3.10+** |
| `pyyaml` | latest |
| `cryptography` | latest |
| `psutil` | latest (optional — CPU/RAM/Disk in `recon`) |

Supported platforms: **Windows 10/11**, **Linux**, **macOS**.

---

## ⚙️ Installation

```bash
# 1. Clone
git clone https://github.com/<your-username>/KillShot.git
cd KillShot

# 2. Virtual environment (recommended)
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
python --version                                      # 3.10+
python -c "import yaml, cryptography, psutil; print('OK')"
```

---

## 🚀 Quick Start

### Terminal 1 — Start the listener

```bash
python c2_listener.py --port 4444
```

```
[C2] 🎧 Listener فعال روی 0.0.0.0:4444
[C2] منتظر beacon یا shell... (Ctrl+C برای خروج)
```

### Terminal 2 — Run the full attack chain

<table>
<tr><th>Shell</th><th>Command</th></tr>
<tr><td>Windows CMD</td><td><code>set lab=safe</code><br><code>python run_lab.py --chain</code></td></tr>
<tr><td>PowerShell</td><td><code>$env:lab = "safe"</code><br><code>python run_lab.py --chain</code></td></tr>
<tr><td>Linux / macOS</td><td><code>export lab=safe</code><br><code>python run_lab.py --chain</code></td></tr>
</table>

Chain order:

```
recon → beacon → shell → persist → seed → ransom → replicator
```

> The `shell` step blocks until you type `exit` in the **listener** terminal.

### Running a single module

```bash
python run_lab.py --module 1 --force     # recon
python run_lab.py --module 2 --force     # beacon  (needs listener)
python run_lab.py --module 3             # shell   (enabled by default)
python run_lab.py --module 4 --force     # persist
python run_lab.py --module 5 --force     # ransom
python run_lab.py --module 6 --force     # replicator
```

> `--force` bypasses `enabled: false` in `config.yaml`.

---

## 📚 Module Reference

### `1` — Reconnaissance (`recon.py`)

**T1082 · T1033 · T1016**

```bash
python run_lab.py --module 1 --force
```

Read-only host information → `sandbox/logs/recon.json`.

**Fields:** `hostname`, `user`, `os`, `os_release`, `architecture`,
`python_version`, `pid`, `cwd`, `ip_local`, `cpu_percent`, `memory_percent`,
`disk_usage_percent`.

---

### `2` — Beacon (`beacon.py`)

**T1071 · T1571**

```bash
python run_lab.py --module 2 --force
```

JSON check-in over TCP → `config.host:config.port`.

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

**T1059.006**

```bash
python run_lab.py --module 3
```

Interactive reverse shell with `cwd` **locked to `sandbox/target/`**.

**Whitelist (default):** `whoami`, `hostname`, `ls`, `dir`, `pwd`, `cd`,
`mkdir`, `rm`, `python`, `powershell`, `cmd`, `net`, `tasklist`,
`systeminfo`, and more.

**Config:** `host`, `port`, `allow_all_commands`, `allowed_commands`,
`dangerous_commands`, `timeout`.

---

### `4` — Persistence (`persist.py`)

**T1547**

```bash
python run_lab.py --module 4 --force
```

**Simulates** three persistence methods — **no real system changes**.

| Method | Simulated target |
|---|---|
| `registry_run` | `HKCU\...\CurrentVersion\Run` |
| `startup_folder` | `%APPDATA%\...\Startup` |
| `python_pth_hook` | `site-packages\KillShot.pth` |

**Output:** `sandbox/logs/persistence.json`.

---

### `5` — Ransomware Simulation (`ransom.py`)

**T1486**

```bash
python run_lab.py --module 5 --force
```

Encrypts every file in `sandbox/target/` with **Fernet** (AES + HMAC).
Key stored in `sandbox/logs/key.bin`. **Fully reversible.**

**Decrypt:**

```bash
python -c "from modules import ransom; print(ransom.decrypt_targets())"
```

---

### `6` — Self-Replication (`replicator.py`)

**T1027**

```bash
python run_lab.py --module 6 --force
```

Copies a source file into `sandbox/target/gen1/`, `gen2/`, `gen3/` —
**inside the sandbox only**.

---

## 🔧 Configuration

`config.yaml`:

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

| Option | How |
|---|---|
| **A** | `enabled: true` in `config.yaml` |
| **B** | `--force` on the CLI |
| **C** | `--chain` (ignores `enabled` flags) |

> `shell` is enabled by default — the demo centerpiece.

### Changing the C2 host

**Single-machine demo:** keep `host: "127.0.0.1"`.

**Two-machine lab** (e.g., Windows attacker + Linux listener):

1. Set `host` in `config.yaml` to the listener's IP (e.g., `192.168.1.42`).
2. Ensure the listener's firewall allows the port.
3. Verify: `Test-NetConnection <ip> -Port 4444` (Windows).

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

---

## 🧹 Cleanup & Recovery

### Restore encrypted files

```bash
python -c "from modules import ransom; print(ransom.decrypt_targets())"
```

```
🔓 3 فایل رمزگشایی شد
```

### Clean up sandbox

```bash
python cleanup.py --check    # preview
python cleanup.py            # interactive
python cleanup.py --yes      # no confirmation
```

`cleanup.py` will:
1. ✅ Remove everything under `sandbox/`
2. ⚠️ Warn if `.enc` files still exist
3. 🔑 Show the path to `key.bin` if present

It **never** touches anything outside `sandbox/`.

---

## 🧠 Design Notes

### Why a "compatibility" `guard.py`?

Real lab frameworks enforce path/host restrictions in `guard.py`. In this
educational edition, `guard.py` is a thin compatibility layer with **hook
points** for future hardening:

```python
def safe_path(path): ...   # hook: enforce sandbox containment
def safe_host(host): ...   # hook: enforce loopback only
def _check_stop():   ...   # hook: honor STOP file
```

Students implement real enforcement and see the difference immediately —
that's the pedagogy.

### Why base64 in `loader.py`?

To demonstrate T1027 (obfuscation) without *actually* hiding intent.
The mapping is documented in comments; the loader is ~40 lines.

### Why loopback by default?

`127.0.0.1` makes the demo safe and self-contained. For multi-machine
demos, set `host` to a lab-network IP and open the firewall.

### Why a whitelist in `shell.py`?

Defense-in-depth: even inside the sandbox, `shell.py` allows only known
commands unless `allow_all_commands: true`. Shows command allowlisting
from the attacker's side.

---

## ⚖️ Legal & Ethics

Kill Shot is **dual-use** research software. Understanding attacker
techniques is essential to defending against them — **only when done
ethically and legally**.

### ✅ You **MAY** use Kill Shot:

- On your own machines and VMs
- In a dedicated, isolated lab network you control
- In a classroom or training environment with instructor permission
- In CTF / cyber-range exercises you are authorized to participate in
- For defensive research (e.g., testing detection rules)

### ❌ You **MAY NOT** use Kill Shot:

- Against any system you do not own or lack written permission to test
- On production networks, corporate systems, or shared infrastructure
- To cause harm, disruption, data loss, or unauthorized access
- To evade detection while conducting real attacks
- To distribute as a "real" malware toolkit

### Applicable laws (non-exhaustive)

| Region | Law |
|---|---|
| 🇺🇸 USA | Computer Fraud and Abuse Act (CFAA), 18 U.S.C. § 1030 |
| 🇬🇧 UK | Computer Misuse Act 1990 |
| 🇪🇺 EU | Directive 2013/40/EU on attacks against information systems |
| 🇮🇷 Iran | قانون جرایم رایانه‌ای |

> Ignorance of the law is **not** a defense.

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
  reproducible adversary simulation is possible and valuable

---

<div align="center">

**Built for learning. Use it responsibly.**

*If you found this useful, ⭐ the repo — and go read the ATT&CK matrix.*

</div>

---

<!-- ═══════════════════════════════════════════════════════════════════
     🇮🇷  فارسی
     ═══════════════════════════════════════════════════════════════════ -->

<div dir="rtl">

# 🇮🇷 فارسی

## 📖 فهرست مطالب

- [Kill Shot چیست؟](#-kill-shot-چیست)
- [Kill Shot چه چیزی نیست](#-kill-shot-چه-چیزی-نیست)
- [نگاشت به MITRE ATT&CK](#-نگاشت-به-mitre-attck)
- [معماری](#-معماری)
- [مدل ایمنی](#-مدل-ایمنی)
- [پیش‌نیازها](#-پیشنیازها)
- [نصب](#-نصب)
- [شروع سریع](#-شروع-سریع)
- [مرجع ماژول‌ها](#-مرجع-ماژولها)
- [پیکربندی](#-پیکربندی)
- [ساختار مخزن](#-ساختار-مخزن)
- [نمونه‌ی اجرا](#-نمونهی-اجرا)
- [پاکسازی و بازیابی](#-پاکسازی-و-بازیابی)
- [یادداشت‌های طراحی](#-یادداشتهای-طراحی)
- [قانون و اخلاق](#️-قانون-و-اخلاق)
- [لایسنس](#-لایسنس)
- [سپاسگزاری](#-سپاسگزاری)

---

## 🧩 Kill Shot چیست؟

**Kill Shot** یک چارچوب ماژولار پایتونی است که **کل چرخه‌ی حیات یک کمپین
مهاجم** را شبیه‌سازی می‌کند — از شناسایی اولیه تا پس از نفوذ — کاملاً
داخل یک sandbox کنترل‌شده.

برای این‌ها ساخته شده:

| 🎯 مخاطب | چرا |
|---|---|
| 🎓 **دانشجوها** | یادگیری ایمن مفاهیم امنیت تهاجمی |
| 🛡️ **تیم آبی** | فهم TTPهای مهاجم برای ساخت تشخیص |
| 🧪 **پژوهشگرها** | نمونه‌سازی سناریوهای شبیه‌سازی مهاجم |
| 🏆 **CTF / cyber-range** | ساخت تمرین‌های بازتولیدپذیر |

هر ماژول به یک **تکنیک MITRE ATT&CK** نگاشت می‌شود و یک **آرتیفکت
برگشت‌پذیر** داخل `sandbox/` تولید می‌کند — بدون تغییر رجیستری، بدون
هوک واقعی استارتاپ، بدون رمزنگاری برگشت‌ناپذیر، بدون ارسال داده به بیرون.

### ویژگی‌های کلیدی

| ویژگی | توضیح |
|---|---|
| 🔒 **sandbox به‌صورت طراحی‌شده** | هر نوشتن فقط داخل `sandbox/` |
| 🔄 **کاملاً برگشت‌پذیر** | رمزگشایی با `sandbox/logs/key.bin` |
| 🧩 **ماژولار** | ۶ ماژول مستقل + ارکستراسیون chain |
| 🎭 **لودر مبهم‌سازی‌شده** | نگاشت base64 ماژول‌ها (نمایش T1027) |
| 📡 **listener محلی C2** | تشخیص خودکار beacon در برابر shell |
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

| ماژول | شناسه | تکنیک | شبیه‌سازی |
|---|---|---|---|
| `recon` | **T1082** | شناسایی اطلاعات سیستم | متریک‌های فقط‌خواندنی |
| `recon` | **T1033** | شناسایی کاربر/مالک سیستم | اطلاعات کاربر جاری |
| `recon` | **T1016** | شناسایی پیکربندی شبکه | فقط IP محلی |
| `beacon` | **T1071** | پروتکل لایه‌ی کاربرد | check-in JSON روی TCP |
| `beacon` | **T1571** | پورت غیراستاندارد | پورت قابل‌تنظیم (پیش‌فرض 4444) |
| `shell` | **T1059.006** | مفسر فرمان: پایتون | reverse shell در sandbox |
| `persist` | **T1547** | اجرای خودکار در بوت/ورود | **شبیه‌سازی** — فقط لاگ |
| `ransom` | **T1486** | رمزنگاری داده برای اثر | رمزنگاری **برگشت‌پذیر** Fernet |
| `replicator` | **T1027** | فایل یا اطلاعات مبهم | لودر base64 + خودکپی |

> همه‌ی تکنیک‌ها **داخل `sandbox/`** و **کاملاً برگشت‌پذیر** هستند —
> به بخش [مدل ایمنی](#-مدل-ایمنی) نگاه کنید.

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
- رمزنگاری از **Fernet (AES-128-CBC + HMAC)** با کلید `sandbox/logs/key.bin`.
- `ransom.decrypt_targets()` هر فایل را به محتوای اصلی برمی‌گرداند.
- `cleanup.py` همه‌چیز را پاک می‌کند و اگر فایل رمزنگاری‌شده وجود دارد هشدار می‌دهد.

### ۳. ماندگاری فقط شبیه‌سازی
- `persist` **هرگز** رجیستری ویندوز، پوشه‌ی Startup، یا `site-packages` را
  تغییر نمی‌دهد. فقط **لاگ** می‌کند در `sandbox/logs/persistence.json`.

### ۴. بدون فعالیت شبکه‌ی بیرونی
- `beacon` و `shell` **فقط** به `host` در `config.yaml` (پیش‌فرض `127.0.0.1`).
- هیچ C2 هاردکدشده، هیچ تولید دامنه، هیچ ارسال داده به بیرون.

### ۵. نگهبان محیط
- `run_lab.py` پرچم صریح (`lab=safe` یا `PYMALSIM_LAB=safe`) لازم دارد.
- مکانیزم فایل `STOP` در همه‌ی حلقه‌های طولانی سیم‌کشی شده.

### ۶. لودر مبهم (آموزشی)
- `loader.py` کد ماژول‌ها (`1`–`6`) را به نام‌های base64 نگاشت می‌کند.
- T1027 (مبهم‌سازی) را بدون پنهان کردن نیت واقعی نشان می‌دهد —
  رشته‌های base64 در کامنت‌ها مستند شده‌اند.

> ⚠️ **یادداشت:** `guard.py` یک **لایه‌ی سازگاری** است. پوشه‌های sandbox را
> می‌سازد و نقاط هوک (`safe_path`، `safe_host`، `_check_stop`) برای
> سخت‌سازی آینده فراهم می‌کند. در نسخه‌ی آموزشی فعلی، برخی هوک‌ها **عمداً
> no-op** هستند — مستند شده تا دانشجوها بفهمند اجرای واقعی کجا قرار می‌گیرد.

---

## 📋 پیش‌نیازها

| مؤلفه | نسخه |
|---|---|
| Python | **3.10+** |
| `pyyaml` | آخرین نسخه |
| `cryptography` | آخرین نسخه |
| `psutil` | آخرین نسخه (اختیاری — CPU/RAM/Disk در `recon`) |

پلتفرم‌ها: **Windows 10/11**، **Linux**، **macOS**.

---

## ⚙️ نصب

```bash
# ۱. کلون
git clone https://github.com/<your-username>/KillShot.git
cd KillShot

# ۲. محیط مجازی (توصیه‌شده)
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
python --version                                      # باید 3.10+ باشد
python -c "import yaml, cryptography, psutil; print('OK')"
```

---

## 🚀 شروع سریع

### ترمینال ۱ — روشن کردن listener

```bash
python c2_listener.py --port 4444
```

```
[C2] 🎧 Listener فعال روی 0.0.0.0:4444
[C2] منتظر beacon یا shell... (Ctrl+C برای خروج)
```

### ترمینال ۲ — اجرای زنجیره‌ی کامل

<table>
<tr><th>Shell</th><th>دستور</th></tr>
<tr><td>Windows CMD</td><td><code>set lab=safe</code><br><code>python run_lab.py --chain</code></td></tr>
<tr><td>PowerShell</td><td><code>$env:lab = "safe"</code><br><code>python run_lab.py --chain</code></td></tr>
<tr><td>Linux / macOS</td><td><code>export lab=safe</code><br><code>python run_lab.py --chain</code></td></tr>
</table>

ترتیب زنجیره:

```
recon → beacon → shell → persist → seed → ransom → replicator
```

> مرحله‌ی `shell` بلاک می‌ماند تا در ترمینال **listener** دستور `exit` بزنید.

### اجرای یک ماژول منفرد

```bash
python run_lab.py --module 1 --force     # recon
python run_lab.py --module 2 --force     # beacon  (نیازمند listener)
python run_lab.py --module 3             # shell   (پیش‌فرض فعال)
python run_lab.py --module 4 --force     # persist
python run_lab.py --module 5 --force     # ransom
python run_lab.py --module 6 --force     # replicator
```

> `--force` پرچم `enabled: false` در `config.yaml` را نادیده می‌گیرد.

---

## 📚 مرجع ماژول‌ها

### `۱` — شناسایی (`recon.py`)

**T1082 · T1033 · T1016**

```bash
python run_lab.py --module 1 --force
```

اطلاعات فقط‌خواندنی → `sandbox/logs/recon.json`.

**فیلدها:** `hostname`، `user`، `os`، `os_release`، `architecture`،
`python_version`، `pid`، `cwd`، `ip_local`، `cpu_percent`، `memory_percent`،
`disk_usage_percent`.

---

### `۲` — Beacon (`beacon.py`)

**T1071 · T1571**

```bash
python run_lab.py --module 2 --force
```

check-in JSON روی TCP → `config.host:config.port`.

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

**T1059.006**

```bash
python run_lab.py --module 3
```

shell معکوس تعاملی با `cwd` **قفل‌شده در `sandbox/target/`**.

**Whitelist (پیش‌فرض):** `whoami`، `hostname`، `ls`، `dir`، `pwd`، `cd`،
`mkdir`، `rm`، `python`، `powershell`، `cmd`، `net`، `tasklist`،
`systeminfo` و بیشتر.

**پیکربندی:** `host`، `port`، `allow_all_commands`، `allowed_commands`،
`dangerous_commands`، `timeout`.

---

### `۴` — ماندگاری (`persist.py`)

**T1547**

```bash
python run_lab.py --module 4 --force
```

**شبیه‌سازی** سه روش ماندگاری — **هیچ تغییر واقعی**.

| روش | هدف شبیه‌سازی‌شده |
|---|---|
| `registry_run` | `HKCU\...\CurrentVersion\Run` |
| `startup_folder` | `%APPDATA%\...\Startup` |
| `python_pth_hook` | `site-packages\KillShot.pth` |

**خروجی:** `sandbox/logs/persistence.json`.

---

### `۵` — شبیه‌سازی باج‌افزار (`ransom.py`)

**T1486**

```bash
python run_lab.py --module 5 --force
```

هر فایل `sandbox/target/` را با **Fernet** (AES + HMAC) رمز می‌کند.
کلید در `sandbox/logs/key.bin`. **کاملاً برگشت‌پذیر.**

**رمزگشایی:**

```bash
python -c "from modules import ransom; print(ransom.decrypt_targets())"
```

---

### `۶` — خودتکثیری (`replicator.py`)

**T1027**

```bash
python run_lab.py --module 6 --force
```

فایل منبع را به `sandbox/target/gen1/`، `gen2/`، `gen3/` کپی می‌کند —
**فقط داخل sandbox**.

---

## 🔧 پیکربندی

`config.yaml`:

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

| گزینه | چطور |
|---|---|
| **A** | `enabled: true` در `config.yaml` |
| **B** | `--force` در CLI |
| **C** | `--chain` (پرچم‌های `enabled` را نادیده می‌گیرد) |

> `shell` به‌طور پیش‌فرض فعال است — ستون اصلی دمو.

### تغییر host در C2

**دموی تک‌ماشینی:** `host: "127.0.0.1"` را نگه دارید.

**آزمایشگاه دوماشینی** (مثلاً Windows مهاجم + Linux listener):

۱. `host` را در `config.yaml` روی IP listener بگذارید (مثلاً `192.168.1.42`).
۲. مطمئن شوید فایروال listener پورت را باز می‌کند.
۳. تست: `Test-NetConnection <ip> -Port 4444` (Windows).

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
    ├── logger.py           # لاگر فایل + کنسول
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

---

## 🧹 پاکسازی و بازیابی

### بازیابی فایل‌های رمزنگاری‌شده

```bash
python -c "from modules import ransom; print(ransom.decrypt_targets())"
```

```
🔓 3 فایل رمزگشایی شد
```

### پاکسازی sandbox

```bash
python cleanup.py --check    # فقط بررسی
python cleanup.py            # تأیید تعاملی
python cleanup.py --yes      # بدون تأیید
```

`cleanup.py`:
۱. ✅ همه‌چیز زیر `sandbox/` را حذف می‌کند
۲. ⚠️ اگر فایل `.enc` هنوز هست هشدار می‌دهد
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

دانشجوها اجرای واقعی محدودیت‌ها را پیاده می‌کنند و تفاوت را فوراً
می‌بینند — این بخشی از آموزش است.

### چرا base64 در `loader.py`؟

برای نمایش T1027 (مبهم‌سازی) بدون *واقعاً* پنهان کردن نیت.
نگاشت در کامنت‌ها مستند شده و لودر ~۴۰ خط است.

### چرا پیش‌فرض loopback است؟

چون `127.0.0.1` دمو را ایمن و خودبسنده می‌کند. برای دموی چندماشینی،
`host` را روی IP شبکه‌ی آزمایشگاهی بگذارید و فایروال پورت را باز کنید.

### چرا whitelist در `shell.py`؟

دفاع در عمق: حتی داخل sandbox، `shell.py` فقط دستورهای شناخته‌شده را
اجازه می‌دهد مگر اینکه `allow_all_commands: true`. این مفهوم
allowlisting فرمان را از سمت مهاجم نشان می‌دهد.

---

## ⚖️ قانون و اخلاق

Kill Shot نرم‌افزار پژوهشی **dual-use** است. فهم تکنیک‌های مهاجم برای
دفاع ضروری است — **فقط وقتی اخلاقی و قانونی انجام شود**.

### ✅ **مجاز** هستید:

- روی ماشین‌ها و VMهای خودتان
- در یک شبکه‌ی آزمایشگاهی ایزوله‌ی اختصاصی
- در کلاس یا محیط آموزشی با مجوز مربی
- در تمرین‌های CTF / cyber-range مجاز
- برای پژوهش دفاعی (تست قوانین تشخیص)

### ❌ **مجاز نیستید**:

- علیه هر سیستمی که مالک آن نیستید یا مجوز کتبی ندارید
- روی شبکه‌های تولیدی، سیستم‌های شرکتی، یا زیرساخت مشترک
- برای ایجاد آسیب، اختلال، از دست رفتن داده، یا دسترسی غیرمجاز
- برای فرار از تشخیص در حین حملات واقعی
- برای توزیع به‌عنوان «جعبه‌ابزار بدافزار واقعی»

### قوانین قابل اعمال (غیرجامع)

| منطقه | قانون |
|---|---|
| 🇺🇸 آمریکا | Computer Fraud and Abuse Act (CFAA)، 18 U.S.C. § 1030 |
| 🇬🇧 بریتانیا | Computer Misuse Act 1990 |
| 🇪🇺 اتحادیه اروپا | Directive 2013/40/EU |
| 🇮🇷 ایران | قانون جرایم رایانه‌ای |

> جهل به قانون **عذر موجه نیست**.

---

## 📄 لایسنس

منتشرشده تحت **لایسنس MIT** — به [LICENSE](LICENSE) نگاه کنید.

لایسنس MIT شامل سلب مسئولیت گارانتی است. با استفاده از Kill Shot،
می‌پذیرید که نرم‌افزار **«همان‌گونه که هست»** بدون هیچ گارانتی ارائه
می‌شود و **مسئولیت کامل استفاده** بر عهده‌ی شماست.

---

## 🙏 سپاسگزاری

- [MITRE ATT&CK®](https://attack.mitre.org/) — پایگاه دانش عمومی
- جامعه‌ی امنیت دفاعی — برای آموختن این‌که **فهم مهاجم اولین قدم برای
  متوقف کردن اوست**
- [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team) و
  [CALDERA](https://github.com/mitre/caldera) — برای اثبات این‌که
  شبیه‌سازی ایمن و بازتولیدپذیر مهاجم ممکن و ارزشمند است

---

<div align="center">

**برای یادگیری ساخته شده. مسئولانه استفاده کنید.**

*اگر این پروژه را مفید یافتید، ⭐ بدهید — و بروید ماتریس ATT&CK را بخوانید.*

</div>

</div>

---

<!-- ═══════════════════════════════════════════════════════════════════
     FOOTER
     ═══════════════════════════════════════════════════════════════════ -->

<div align="center">

<p>
  <a href="#-english"><img src="https://img.shields.io/badge/🇬🇧_English-0D1117?style=for-the-badge" /></a>
  <a href="#-فارسی"><img src="https://img.shields.io/badge/🇮🇷_فارسی-0D1117?style=for-the-badge" /></a>
</p>

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=120&section=footer" />

**Made with ❤️ for the defensive-security community.**
**ساخته‌شده با ❤️ برای جامعه‌ی امنیت دفاعی.**

</div>
