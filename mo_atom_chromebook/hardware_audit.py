#!/usr/bin/env python3
"""Read-only MO/ATOM host inventory. Uses Python standard library only."""
from __future__ import annotations
import json, os, platform, shutil, subprocess
from pathlib import Path
from datetime import datetime, timezone

def command_output(args):
    try:
        p = subprocess.run(args, capture_output=True, text=True, timeout=8, check=False)
        return (p.stdout or p.stderr).strip()[:12000]
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return None

def main():
    mem = None
    try:
        for line in Path("/proc/meminfo").read_text().splitlines():
            if line.startswith("MemTotal:"):
                mem = int(line.split()[1]) * 1024
                break
    except OSError:
        pass
    disks = []
    for p in ("/", str(Path.home())):
        try:
            u = shutil.disk_usage(p)
            disks.append({"path": p, "total_bytes": u.total, "free_bytes": u.free})
        except OSError:
            pass
    report = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "hostname": platform.node(),
        "os": platform.platform(),
        "architecture": platform.machine(),
        "python": platform.python_version(),
        "logical_cpu_count": os.cpu_count(),
        "memory_total_bytes": mem,
        "disks": disks,
        "gpu_nvidia_smi": command_output(["nvidia-smi"]),
        "pci_devices": command_output(["bash", "-lc", "command -v lspci >/dev/null && lspci | head -80"]),
        "network_interfaces": list(__import__("socket").if_nameindex()),
        "safety": "Read-only inventory; no hardware settings changed and no network scan performed."
    }
    print(json.dumps(report, indent=2))
    Path("mo_atom_host_inventory.json").write_text(json.dumps(report, indent=2) + "\n")
    print("\nSaved: mo_atom_host_inventory.json")

if __name__ == "__main__":
    main()
