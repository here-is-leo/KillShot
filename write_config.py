content = """lab:
  sandbox_root: "sandbox"
  log_level: "INFO"
  stop_file: "STOP"

modules:
  recon:
    enabled: false
    save_to: "logs/recon.json"

  beacon:
    enabled: false
    host: "0.0.0.0"
    port: 4444
    interval_sec: 5
    max_attempts: 3

  shell:
    enabled: true
    host: "0.0.0.0"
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
"""
open("config.yaml", "w", encoding="utf-8").write(content)
print("config.yaml written")