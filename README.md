# SyncPath

**SyncPath** is a modern, scalable workflow orchestration platform designed to programmatically author, schedule, and monitor complex data pipelines and task workflows.

---

## 🌟 Features

- **Dynamic Workflow Definitions**: Define workflows as Directed Acyclic Graphs (DAGs) using clean, expressive code.
- **Distributed Architecture**: Scale seamlessly across multi-node clusters with robust task scheduling and execution.
- **Multi-Language Support**: Author and interact with workflows using Python, Go, Java, or TypeScript via specialized SDKs.
- **Extensible Providers**: Integrations with cloud services, databases, messaging queues, and enterprise tools.
- **Modern Web Dashboard**: Monitor DAG runs, track logs, inspect task states, and manage executions via an interactive web interface.
- **Command-Line Interface (`syncpath-ctl`)**: Powerful CLI tool for cluster administration, DAG management, and system inspection.

---

## 📁 Repository Overview

```
syncpath/
├── syncpath-core/        # Core engine, API services, UI, and scheduler
├── task-sdk/             # Python Task Execution SDK
├── syncpath-ctl/         # Command-line interface and CLI utilities
├── go-sdk/               # Go language SDK
├── java-sdk/             # Java language SDK
├── ts-sdk/               # TypeScript SDK and client modules
├── providers/            # Modular provider integrations
└── docs/                 # Project documentation
```

---

## 🚀 Quick Start

### Installation

Install `syncpath-core` and CLI tools via Python package manager:

```bash
pip install syncpath-core syncpath-ctl
```

### Initializing the System

Initialize the configuration and database schema:

```bash
syncpath-ctl db init
```

### Running the Services

Start the SyncPath scheduler and web server:

```bash
# Start the scheduler
syncpath-ctl scheduler

# Start the web UI server (runs on http://localhost:8080 by default)
syncpath-ctl webserver
```

---

## 🛠️ Multi-Language SDKs

SyncPath provides first-class support for multiple programming environments:

- **Python SDK**: Included in `task-sdk/`
- **Go SDK**: Located in `go-sdk/`
- **Java SDK**: Located in `java-sdk/`
- **TypeScript SDK**: Located in `ts-sdk/`

---

## 📄 License & Attribution

SyncPath is maintained by **Lakshmi Neharika Anchula** (<lakshmianchula10@gmail.com>).

Copyright © 2026 Lakshmi Neharika Anchula. Licensed under the Apache License, Version 2.0.
