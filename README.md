# 🔍 Multi-Threaded Port Scanner CLI

A multi-threaded TCP port scanner command-line tool built with Python, supporting flexible port selection, banner grabbing, configurable concurrency/timeouts, and structured JSON output.

## Overview

This project was built as a hands-on exercise in network programming, concurrency, and modular CLI design in Python. It allows users to scan single ports, lists, or ranges against a target host, inspect service banners on open ports, and export results to JSON.

## Features

- 🎯 Scan a single port (`80`), a comma-separated list (`22,80,443`), or a port range (`1-1024`)
- ⚡ Multi-threaded scanning (`1` to `1000` threads) using a thread-safe queue and lock
- ⏱️ Configurable socket timeout (`0` to `60.0` seconds) with input validation
- 🏷️ Banner grabbing for open ports, with an HTTP `HEAD` fallback probe
- 📄 Automatic JSON export with `.json` extension normalization and directory creation
- 🖥️ Clean CLI argument parsing and validation via `argparse`

## Scan Design

| Aspect | Behavior |
|---|---|
| Transport protocol | TCP (`AF_INET`, `SOCK_STREAM`) |
| Task distribution | `queue.Queue` across worker threads |
| Result synchronization | `threading.Lock` protecting shared results |
| Output format | JSON (`target` and `results` with `port`, `status`, `banner`) |

Each scanned port is checked for connectivity, optionally probed for a service banner when open, and recorded safely into the results list before sorting and optional JSON export.

## Project Structure

```text
port-scanner/
├── main.py          # CLI entry point, port spec parser, and JSON exporter
├── scaner.py        # PortScanner class (TCP checks, banner grabbing, threading)
├── CLI.py           # Argument parser and custom validators
├── README.md
└── .gitignore
```

## Installation

```bash
git clone https://github.com/yahya-toualbia/<your-repo-name>.git
cd <your-repo-name>
```

No external third-party packages are required — it runs on Python's standard library.

## Usage

Scan a single port:

```bash
python main.py 127.0.0.1 -p 80
```

Scan a port range with custom threads and timeout:

```bash
python main.py 127.0.0.1 -p 1-1024 -t 50 --timeout 1.5
```

Save results to a JSON file:

```bash
python main.py 127.0.0.1 -p 22,80,443 -t 20 --timeout 2.0 -o scan_results
```

## Tech Stack

- Python 3 (standard library: `socket`, `threading`, `queue`, `argparse`, `json`, `pathlib`, `math`)

## Disclaimer

This project was built for educational purposes as part of a self-directed learning path in networking and Python development. Only scan hosts and networks that you own or have explicit authorization to test.

## Author

Built by [yahya-toualbia](https://github.com/yahya-toualbia) — part of an ongoing journey into cybersecurity and software development.
