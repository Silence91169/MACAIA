# MACAIA
**Mac AI Assistant with System Control**

[![CI](https://github.com/Silence91169/MACAIA/actions/workflows/ci.yml/badge.svg)](https://github.com/Silence91169/MACAIA/actions/workflows/ci.yml)

> **Status:** early prototype. Today it is a terminal chat loop where a local Llama 3 model (via Ollama) can open or quit macOS apps. Voice, GUI and memory below are planned.

MACAIA is a locally running AI-powered assistant designed to act as an intelligent operating layer on macOS.

## 🚀 Features (Planned)

- Local LLM integration using Ollama
- macOS system control via AppleScript
- Voice interaction (Speech-to-Text + Text-to-Speech)
- Modular tool-based architecture
- Persistent memory system
- GUI-based interaction (PySide6)
- Scalable multi-device architecture (Future)

---

## 🧠 Architecture Overview

User (Voice/Text)
        ↓
GUI Layer (PySide6)
        ↓
AI Brain (Local LLM via Ollama)
        ↓
Intent Detection + Tool Router
        ↓
System Control Modules
        ↓
macOS Automation (AppleScript)

---

## 🛠 Tech Stack

- Python
- Ollama (Local LLM)
- PySide6 (GUI)
- SQLite (Memory)
- AppleScript (macOS automation)
- Whisper (Speech Recognition - Planned)

---

## 📌 Phase 1 Goal

- Connect Python to Ollama
- Implement basic chat loop
- Implement structured tool execution
- Basic macOS app control

---

## 🔒 Security

All system commands are executed through controlled tool modules to prevent arbitrary command execution.

---

## 📅 Roadmap

Phase 1 – Core AI Engine  
Phase 2 – macOS Control Tools  
Phase 3 – Voice Integration  
Phase 4 – Memory System  
Phase 5 – GUI System  
Phase 6 – Multi-device Expansion  

---

## 👨‍💻 Creator
Shitanshu

---

## Safety model

The LLM decides *which* tool to call, but it never writes commands:

- App names from model output must match a strict allow-pattern before any system call.
- Names are passed as process arguments (`open -a <name>`, `osascript ... <name>`), never interpolated into shell or AppleScript source.
- Closing an app asks it to quit gracefully; there is no `pkill` pattern matching that a bad model output could widen to unrelated processes.

## Run

```bash
ollama pull llama3 && ollama serve   # in another terminal
pip install -r requirements.txt
python app.py
```

## Tests

```bash
pip install pytest requests
pytest -q   # 22 tests, no Ollama or macOS needed
```

## License

[MIT](LICENSE)
