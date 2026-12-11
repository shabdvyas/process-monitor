#!/usr/bin/env python3
"""Process Monitor - list running processes sorted by CPU or memory usage.

Uses only the standard library: reads `ps` on Unix-like systems and
`tasklist` on Windows, so it works without any third-party package.

Usage:
    python3 process_monitor.py [--sort cpu|mem] [--top N] [--filter TEXT]
"""
import argparse
import platform
import subprocess
import sys


def list_processes_unix():
    """Return a list of process dicts from `ps aux`."""
    result = subprocess.run(["ps", "aux"], capture_output=True, text=True, check=True)
    processes = []
    for line in result.stdout.splitlines()[1:]:
        parts = line.split(None, 10)
        if len(parts) < 11:
            continue
        processes.append({
            "pid": parts[1],
            "user": parts[0],
            "cpu": float(parts[2]),
            "mem": float(parts[3]),
            "command": parts[10],
        })
    return processes


def list_processes_windows():
    """Return a list of process dicts from `tasklist` (memory in KB)."""
    result = subprocess.run(["tasklist", "/FO", "CSV", "/NH"],
                            capture_output=True, text=True, check=True)
    processes = []
    for line in result.stdout.splitlines():
        fields = [f.strip('"') for f in line.split('","')]
        if len(fields) < 5:
            continue
        mem_kb = int(fields[4].replace(",", "").replace(" K", ""))
        processes.append({
            "pid": fields[1],
            "user": "-",
            "cpu": 0.0,
            "mem": mem_kb / 1024.0,
            "command": fields[0],
        })
    return processes


def main():
    parser = argparse.ArgumentParser(description="List running processes by CPU or memory.")
    parser.add_argument("--sort", choices=("cpu", "mem"), default="mem",
                        help="Sort by CPU or memory usage (default: mem)")
    parser.add_argument("--top", type=int, default=10,
                        help="Show the top N processes (default: 10)")
    parser.add_argument("--filter", default=None,
                        help="Only show processes whose command contains this text")
    args = parser.parse_args()

    try:
        if platform.system() == "Windows":
            processes = list_processes_windows()
        else:
            processes = list_processes_unix()
    except (subprocess.CalledProcessError, FileNotFoundError) as exc:
        print(f"Error listing processes: {exc}")
        return 1

    if args.filter:
        needle = args.filter.lower()
        processes = [p for p in processes if needle in p["command"].lower()]

    processes.sort(key=lambda p: p[args.sort], reverse=True)
    print(f"Running processes: {len(processes)}  (sorted by {args.sort.upper()}, top {args.top})")
    print(f"{'PID':>8} {'USER':<12} {'CPU %':>7} {'MEM %':>7}  COMMAND")
    print("-" * 90)
    for proc in processes[:args.top]:
        print(f"{proc['pid']:>8} {proc['user']:<12} {proc['cpu']:>7.1f} "
              f"{proc['mem']:>7.1f}  {proc['command'][:60]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
