#!/usr/bin/env python3
"""
hispace_init.py — Idempotent HISPACE context bootstrap for a project.
Running this on ANY project directory (new or existing) produces the same
homeostatic state regardless of how many times it's run.

Usage: python hispace_init.py <project_root>
Example: python hispace_init.py ~/projects/_active/PrizeMap_PokemonTCG
"""
import sys
import json
import os
from pathlib import Path
from datetime import datetime, timezone

TRACES_TTL_DAYS = 30
HR = "═" * 50


def ts():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+08:00")


def bold(msg: str) -> str:
    return f"\033[1m{msg}\033[0m"


def ok(msg: str) -> str:
    return f"  ✅ {msg}"


def skip(msg: str) -> str:
    return f"  ⏭️  {msg}"


def info(msg: str) -> str:
    return f"  ℹ️  {msg}"


def warn(msg: str) -> str:
    return f"  ⚠️  {msg}"


def idempotent_write(path: Path, content: str) -> bool:
    """Write only if content differs. Returns True if written."""
    if path.exists() and path.read_text(encoding="utf-8") == content:
        return False
    path.write_text(content, encoding="utf-8")
    return True


def ensure_dirs(root: Path) -> dict:
    """Create context_engine directory structure. Returns dict of what was created."""
    created = {}
    dirs = [
        "context_engine/TRACES",
        "context_engine/AGENTS/CEO",
        "context_engine/AGENTS/PM",
        "context_engine/AGENTS/BUILDER",
        "context_engine/BUILD_HISTORY",
    ]
    for d in dirs:
        p = root / d
        existed = p.exists()
        p.mkdir(parents=True, exist_ok=True)
        created[d] = not existed
    return created


def make_bootstrap(project_name: str) -> str:
    return json.dumps(
        {
            "$schema": "https://hispace.gellmu.xyz/schema/bootstrap/v1",
            "project": project_name,
            "homeostatic": True,
            "idempotent": True,
            "bootstrap_version": "1.0.0",
            "setup_steps": [
                {
                    "step": 1,
                    "action": "LOAD_PROJECT_STATE",
                    "reads": ["PORTFOLIO.md", "PROJECT.md"],
                    "produces": "MANIFEST.json",
                },
                {
                    "step": 2,
                    "action": "SCAN_TRACES",
                    "reads": ["context_engine/TRACES/*.trace"],
                    "produces": "STATE.json.last_trace",
                },
                {
                    "step": 3,
                    "action": "VERIFY_STATE",
                    "reads": ["STATE.json", "context_engine/TRACES/latest.trace"],
                    "produces": "STATE.json",
                },
                {
                    "step": 4,
                    "action": "LOAD_ACTIVE_CONTEXT",
                    "reads": ["_active/**"],
                    "produces": "active_context_summary",
                },
            ],
            "invariants": [
                "STATE.json must always reflect the most recent trace timestamp",
                "BOOTSTRAP.json must never contain hardcoded absolute paths",
                "Any tool may be re-run N times and produce identical state",
            ],
        },
        indent=2,
    )


def make_state(project_name: str) -> str:
    return json.dumps(
        {
            "$schema": "https://hispace.gellmu.xyz/schema/state/v1",
            "project": project_name,
            "state_version": "1.0.0",
            "generated": ts(),
            "homeostatic": {
                "status": "COLD",
                "last_trace_id": None,
                "trace_count": 0,
                "bootstrap_count": 0,
                "stalled_threshold_days": 7,
            },
            "dimensions": {
                f"D{i}": {"state": "UNKNOWN", "score": 0}
                for i in range(1, 9)
            },
            "tasks": {"in_progress": [], "stalled": [], "parked": [], "done": []},
            "stalled_warnings": [],
            "last_session_summary": None,
        },
        indent=2,
    )


def make_manifest(root: Path, name: str) -> str:
    pages_target = 52
    if (root / "LOGBOOK_v1_DRAFT.md").exists():
        with open(root / "LOGBOOK_v1_DRAFT.md") as f:
            content = f.read()
            if "52" in content[:500]:
                pages_target = 52

    return json.dumps(
        {
            "$schema": "https://hispace.gellmu.xyz/schema/manifest/v1",
            "name": name,
            "version": "1.0.0",
            "generated": ts(),
            "project_type": "unknown",
            "status": "UNKNOWN",
            "build_status": "UNBUILT",
            "active_goal": "TBD",
            "dimensions": {
                f"D{i}": {"state": "UNKNOWN", "gap": "Not yet assessed", "score": 0}
                for i in range(1, 9)
            },
            "files": {
                "spec": "TBD",
                "sales_copy": "TBD",
                "launch_checklist": "TBD",
                "current_pdf_pages": 0,
                "target_pdf_pages": pages_target,
            },
            "active_context_summary": "HISPACE context just bootstrapped.",
        },
        indent=2,
    )


def run(root_str: str) -> None:
    root = Path(root_str).expanduser().resolve()
    if not root.exists():
        print(f"❌ Directory not found: {root}")
        sys.exit(1)

    print(f"\n{bold(HR)}")
    print(f"{bold('HISPACE — Idempotent Bootstrap')}")
    print(f"{bold(HR)}")
    print(f"  Project: {root.name}")
    print(f"  Root:    {root}")
    print(f"  Time:    {ts()}\n")

    ce = root / "context_engine"
    ce.mkdir(parents=True, exist_ok=True)

    dirs_created = ensure_dirs(root)

    # Write BOOTSTRAP
    bootstrap_content = make_bootstrap(root.name)
    bp_file = ce / "BOOTSTRAP.json"
    bp_written = idempotent_write(bp_file, bootstrap_content)
    print(ok(f"BOOTSTRAP.json {'(written, was stale)' if bp_written else '(unchanged)'}"))

    # Write STATE
    state_content = make_state(root.name)
    st_file = ce / "STATE.json"
    st_written = idempotent_write(st_file, state_content)
    print(ok(f"STATE.json    {'(written, was stale)' if st_written else '(unchanged)'}"))

    # Write MANIFEST
    manifest_content = make_manifest(root, root.name)
    mf_file = ce / "MANIFEST.json"
    mf_written = idempotent_write(mf_file, manifest_content)
    print(ok(f"MANIFEST.json {'(written, was stale)' if mf_written else '(unchanged)'}"))

    # Write README in TRACES
    readme = (
        "# HISPACE Traces\n"
        + "# Each .trace file is a pheromone — a record left by an agent after a meaningful action.\n"
        + "# Future sessions read these to reconstruct context without re-executing the work.\n"
        + "# Naming: {YYYY-MM-DD}_{HHMMSS}_{agent-name}_{action}.trace\n"
        + "# TTL: 30 days (older traces are candidates for archival)\n"
    )
    trace_readme = ce / "TRACES" / "README.md"
    idempotent_write(trace_readme, readme)

    print(f"\n{ok('context_engine/ bootstrapped')}")
    for d, created in dirs_created.items():
        print(f"  {'📁 created' if created else '📂 exists'} {d}/")

    # Write first trace if TRACES is empty
    traces_dir = ce / "TRACES"
    existing_traces = [f for f in traces_dir.glob("*.trace") if f.name != "README.md"]
    if not existing_traces:
        first_trace = traces_dir / f"{datetime.now().strftime('%Y-%m-%d')}_000000_HERMES_BOOTSTRAP.trace"
        trace_content = json.dumps(
            {
                "trace_id": "BOOTSTRAP",
                "timestamp": ts(),
                "agent": "HERMES",
                "action": "HISPACE_BOOTSTRAP",
                "project": root.name,
                "message": "Context bootstrapped. HISPACE homeostatic state established.",
                "state_snapshot": {"dimensions": {f"D{i}": "UNKNOWN" for i in range(1, 9)}},
                "next_action": "Assess each dimension, fill STATE.json gaps",
            },
            indent=2,
        )
        first_trace.write_text(trace_content, encoding="utf-8")
        print(ok(f"First trace written: {first_trace.name}"))

    print(f"\n{bold(HR)}")
    print(f"✅ HISPACE bootstrap complete for '{root.name}'")
    print(f"   Run again anytime — it's idempotent. State stays consistent.\n")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python hispace_init.py <project_root>")
        print("Example: python hispace_init.py ~/projects/_active/PrizeMap_PokemonTCG")
        sys.exit(1)
    run(sys.argv[1])
