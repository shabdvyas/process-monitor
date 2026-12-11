# Process Monitor

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

A command-line tool that lists the running processes on your computer, sorted by CPU or memory usage, so you can quickly find what is using the most resources. Standard library only — no third-party packages needed.

## Features

- Lists running processes with PID, user, CPU %, memory %, and command
- Sort by memory (default) or CPU with `--sort`
- `--top N` to show only the heaviest processes
- `--filter TEXT` to show only processes matching a name
- Works on Linux/macOS (`ps`) and Windows (`tasklist`)

## How to Run

```bash
python3 process_monitor.py
python3 process_monitor.py --sort cpu --top 5
python3 process_monitor.py --filter chrome
```

## Example Output

```
Running processes: 142  (sorted by MEM, top 10)
     PID USER         CPU %   MEM %  COMMAND
------------------------------------------------------------------------------------------
    1234 shabd         2.1    12.4  /usr/bin/python3 app.py
    2345 shabd         0.5     8.2  /usr/bin/chrome --type=renderer
```

## Author

**Shabd Vyas** — [github.com/shabdvyas](https://github.com/shabdvyas)
