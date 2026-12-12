#!/usr/bin/env python3
"""MO/ATOM starter dispatcher. Standard library only; no external actions."""
from __future__ import annotations

import json
from pathlib import Path
import sys
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent
CONFIG_PATH = ROOT / "agent_config.json"
LEDGER_PATH = ROOT / "research_ledger.jsonl"

def load_config():
    with CONFIG_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)

def status():
    cfg = load_config()
    print(f"{cfg['project']} v{cfg['version']}")
    print(f"Control station: {cfg['control_station']}")
    print(f"Compute strategy: {cfg['compute_strategy']}")
    print(f"Agents: {cfg['agent_count']}")
    print("\nApproval gates:")
    for action, required in cfg["approval"].items():
        print(f"  {action}: {'REQUIRED' if required else 'not required'}")
    print("\nResearch agents:")
    for agent in cfg["agents"]:
        print(f"  {agent['id']}: {agent['role']}")
    print("\nFirst assignment:", cfg["first_assignment"]["subject"])
    print("Mode: SAFE STARTER — no hardware or paid backend is connected.")

def research(subject):
    cfg = load_config()
    record = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "project": cfg["project"],
        "subject": subject,
        "status": "PLANNED",
        "evidence_label": "UNRESOLVED",
        "method": "Not yet executed; research plan only",
        "source": None,
        "notes": "Add verified sources and parameters before calculations."
    }
    with LEDGER_PATH.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")
    print(f"Research task recorded: {subject}")
    print("Status: PLANNED — no calculation or experiment was run.")
    print(f"Ledger: {LEDGER_PATH}")

def main():
    args = sys.argv[1:]
    if not args or args[0] in {"help", "--help", "-h"}:
        print("Commands: status | research <subject>")
        return
    if args[0] == "status":
        status()
    elif args[0] == "research" and len(args) >= 2:
        research(" ".join(args[1:]))
    else:
        print("Unknown command. Use: python3 mo_atom_engine.py help")
        raise SystemExit(2)

if __name__ == "__main__":
    main()
