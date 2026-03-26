# 📁 Bulk File Renamer

A reliable and test-driven Python utility for safely renaming files in bulk.
Built with a focus on clean architecture, edge-case handling, and production-ready practices.

![Python](https://img.shields.io/badge/python-3.10%2B-blue)  ![Tests](https://img.shields.io/badge/tests-pytest-green)  ![Status](https://img.shields.io/badge/status-active-brightgreen)  ![License](https://img.shields.io/badge/license-MIT-blue)

---

## 🚀 Features

* 🔢 Sequential file renaming
* 🏷️ Custom prefix and suffix support
* 🔠 Zero-padding (e.g., `001`, `002`)
* 🛡️ Collision detection (prevents overwrites)
* 👀 Test-drive mode (preview changes before applying)
* 📂 Ignores directories automatically
* 🧪 Fully tested with `pytest` (edge cases + stress tests)

---

## 📦 Project Structure

```
project/
│
├── src/
│   └── bulk-file-renamer.py
│
├── tests/
│   ├── test_core.py
│   ├── test_edge_cases.py
│   ├── test_collisions.py
│   └── test_stress.py
│
└── README.md
```

---

## ⚙️ Installation

```bash
git clone https://github.com/your-username/bulk-file-renamer.git
cd bulk-file-renamer
python -m pip install -r requirements.txt
```

---

## ▶️ Usage

Run the script:

```bash
python src/bulkfilerenamer.py
```

You’ll be prompted for:

* Folder path
* Prefix / suffix (optional)
* Starting number
* Padding
* Test drive mode

---

## 🧪 Running Tests

```bash
python -m pytest/tests
```

Tests include:

* Core functionality
* Edge cases (empty folders, invalid paths)
* Collision handling
* Large-scale stress testing (1000+ files)

---

## 🧠 Design Highlights

* Uses `pathlib` for clean file handling
* Separation of logic and CLI for testability
* Defensive programming (validation + error handling)
* Deterministic file ordering
* Safe-by-default behavior (no silent overwrites)

---

## 💡 Example

Before:

```
a.txt
b.txt
c.txt
```

After:

```
file_001_done.txt
file_002_done.txt
file_003_done.txt
```

---

## 👤 Author

MIT LICENSE | SOUMIK HALDER | 2026

---
