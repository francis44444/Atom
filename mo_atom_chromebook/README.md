# MO/ATOM Chromebook Starter

A safe, CPU-first command center for the MO/ATOM Universal Intelligence Engine.

## First-day architecture

- Chromebook: control station and development terminal.
- Google Colab: cloud notebook compute.
- GitHub: source code, research records, and version history.
- Python: dispatcher, agent registry, approval gates, and evidence ledger.
- Qiskit/PennyLane: later quantum simulation modules.
- Dell/Alienware/Raspberry Pi/Arduino: later connected compute and instrument layer.

## Run on Chromebook

1. Open ChromeOS Settings -> About ChromeOS -> Developers.
2. Enable **Linux development environment** if available.
3. Open Terminal.
4. Run:

```bash
sudo apt update
sudo apt install -y python3
git clone https://github.com/francis44444/Atom.git
cd Atom/mo_atom_chromebook
python3 mo_atom_engine.py status
python3 mo_atom_engine.py research OH
```

If Linux is unavailable, open Google Colab and upload `mo_atom_engine.py`, or open this repository in GitHub and use the browser-based workflow.

## Safety and provenance

- No API keys or passwords belong in this repository.
- No physical instrument, backend, QPU, purchase, or experiment is activated by this starter.
- Experiments and backend changes require explicit human approval.
- Simulated results must be labelled **SIMULATION**, never QPU measurements.
- Every research claim should retain its source, date, method, and evidence status.

## First research assignment

OH radical, with a provenance-first workflow:
1. Define the molecule, charge, spin multiplicity, basis set, and geometry.
2. Record the source of each parameter.
3. Run a classical reference calculation before quantum simulation.
4. Compare simulator results with reference values.
5. Request approval before any paid cloud/QPU execution or physical experiment.
