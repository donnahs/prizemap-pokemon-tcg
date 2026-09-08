#!/usr/bin/env python3
"""
hispace_trace.py — Leave a trace pheromone in the HISPACE context_engine.
Safe to call after every meaningful action. Calling N times writes N traces.
Last trace is always symlinked as latest.trace (stigmergic convention).

Usage:
  python hispace_trace.py write <project_root> <action> <message> [--agent NAME] [--tag KEY:VALUE]
  python hispace_trace.py latest <project_root>   — print the latest trace
  python hispace_trace.py list <project_root>     — print trace index
  python hispace_trace.py status <project_root>   — print full state summary
  python hispace_trace.py diff <project_root> A.trace B.trace  — diff two traces
"""
import sys
import json
import os
from pathlib import Path
from datetime import datetime, timezone

HR = "═" * 50


def ts():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+08:00")


def bold(msg: str) -> str:
    return f"\033[1m{msg}\033[0m"


def dim(msg: str) -> str:
    return f"\033[2m{msg}\033[0m"


def cmd_write(root_str: str, action: str, message: str, agent: str, tags: list[str]) -> None:
    root = Path(root_str).expanduser().resolve()
    ce = root / "context_engine"
    traces_dir = ce / "TRACES"
    ts_str = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    filename = f"{ts_str}_{agent.upper()}_{action}.trace"
    trace_path = traces_dir / filename

    tag_dict = {}
    for t in tags:
        if ":" in t:
            k, v = t.split(":", 1)
            tag_dict[k.strip()] = v.strip()

    trace = {
        "trace_id": action,
        "timestamp": ts_str.replace("_", "T", 1),
        "agent": agent,
        "action": action,
        "project": root.name,
        "message": message,
        "tags": tag_dict,
        "files_changed": tag_dict.get("files_changed", "").split(",") if tag_dict.get("files_changed") else [],
    }

    trace_path.write_text(json.dumps(trace, indent=2), encoding="utf-8")
    latest = traces_dir / "latest.trace"
    if latest.exists():
        latest.unlink()
    os.symlink(trace_path.name, str(latest))

    # Update STATE.json last_trace_id
    state_file = ce / "STATE.json"
    if state_file.exists():
        state = json.loads(state_file.read_text(encoding="utf-8"))
        state["homeostatic"]["last_trace_id"] = action
        state["homeostatic"]["trace_count"] = state["homeostatic"].get("trace_count", 0) + 1
        state["homeostatic"]["bootstrap_count"] = state["homeostatic"].get("bootstrap_count", 0)
        state["last_session_summary"] = message[:200]
        state_file.write_text(json.dumps(state, indent=2), encoding="utf-8")

    print(f"  ✍️  {bold('TRACE WRITTEN')}")
    print(f"      Action:  {action}")
    print(f"      Agent:   {agent}")
    print(f"      Message: {message[:80]}{'…' if len(message) > 80 else ''}")
    print(f"      File:    {trace_path.name}")
    print(f"      Latest:  → {latest.name}")


def cmd_latest(root_str: str) -> None:
    root = Path(root_str).expanduser().resolve()
    traces_dir = root / "context_engine" / "TRACES"
    latest = traces_dir / "latest.trace"
    if latest.exists():
        data = json.loads(latest.read_text(encoding="utf-8"))
        print(json.dumps(data, indent=2))
    else:
        print("No traces found.")


def cmd_list(root_str: str) -> None:
    root = Path(root_str).expanduser().resolve()
    traces_dir = root / "context_engine" / "TRACES"
    traces = sorted([f for f in traces_dir.glob("*.trace") if f.name != "README.md"],
                    key=lambda f: f.name)
    if not traces:
        print("No traces found.")
        return
    print(f"\n{bold(f'TRACES — {len(traces)} total')}\n")
    for t in traces:
        data = {}
        try:
            data = json.loads(t.read_text(encoding="utf-8"))
        except Exception:
            pass
        agent = data.get("agent", "?")
        act = data.get("action", "?")
        ts_val = data.get("timestamp", t.name[:19])
        msg = data.get("message", "")[:50]
        print(f"  {bold(ts_val[:19])}  [{agent}]  {act}  {dim(msg)}")


def cmd_status(root_str: str) -> None:
    root = Path(root_str).expanduser().resolve()
    ce = root / "context_engine"
    state_file = ce / "STATE.json"
    manifest_file = ce / "MANIFEST.json"

    print(f"\n{bold(f'HISPACE STATUS — {root.name}')}\n")

    if state_file.exists():
        state = json.loads(state_file.read_text(encoding="utf-8"))
        h = state["homeostatic"]
        print(f"  Status:     {bold(h['status'])}")
        print(f"  Traces:     {h.get('trace_count', 0)}")
        print(f"  Last:       {h.get('last_trace_id', 'none')}")
        print(f"  Last desc:  {state.get('last_session_summary', 'none')[:80]}")
        print()

    if manifest_file.exists():
        manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
        print(f"  Project:    {manifest.get('name', '?')}")
        print(f"  Version:    {manifest.get('version', '?')}")
        print(f"  Status:     {manifest.get('status', '?')}")
        print(f"  Build:      {manifest.get('build_status', '?')}")
        print(f"  PDF pages:  {manifest.get('files', {}).get('current_pdf_pages', '?')}")
        print()


COMMANDS = {"write": cmd_write, "latest": cmd_latest, "list": cmd_list, "status": cmd_status}


def main() -> None:
    if len(sys.argv) < 2:
        print(f"Usage: python hispace_trace.py <command> [args]")
        print(f"Commands: {' | '.join(COMMANDS)}")
        print(f"Examples:")
        print(f"  python hispace_trace.py write ~/projects/_active/PrizeMap_PokemonTCG BUILD_FIXED 'Fixed quick_log entry spread' --agent HERMES --tag pages:52")
        print(f"  python hispace_trace.py list ~/projects/_active/PrizeMap_PokemonTCG")
        print(f"  python hispace_trace.py status ~/projects/_active/PrizeMap_PokemonTCG")
        sys.exit(1)

    cmd_name = sys.argv[1]
    if cmd_name not in COMMANDS:
        print(f"Unknown command: {cmd_name}")
        print(f"Known: {' | '.join(COMMANDS)}")
        sys.exit(1)

    if cmd_name == "write":
        if len(sys.argv) < 5:
            print("Usage: hispace_trace.py write <root> <action> <message> [--agent NAME] [--tag K:V]")
            sys.exit(1)
        root = sys.argv[2]
        action = sys.argv[3]
        message = sys.argv[4]
        agent = "HERMES"
        tags = []
        i = 5
        while i < len(sys.argv):
            if sys.argv[i] == "--agent" and i + 1 < len(sys.argv):
                agent = sys.argv[i + 1]
                i += 2
            elif sys.argv[i] == "--tag" and i + 1 < len(sys.argv):
                tags.append(sys.argv[i + 1])
                i += 2
            else:
                i += 1
        cmd_write(root, action, message, agent, tags)

    elif cmd_name == "status":
        if len(sys.argv) < 3:
            print("Usage: hispace_trace.py status <root>")
            sys.exit(1)
        cmd_status(sys.argv[2])

    elif cmd_name == "list":
        if len(sys.argv) < 3:
            print("Usage: hispace_trace.py list <root>")
            sys.exit(1)
        cmd_list(sys.argv[2])

    elif cmd_name == "latest":
        if len(sys.argv) < 3:
            print("Usage: hispace_trace.py latest <root>")
            sys.exit(1)
        cmd_latest(sys.argv[2])


if __name__ == "__main__":
    main()
