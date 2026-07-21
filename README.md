# 🛡️ AI Ethics Constitution — Open Parser Carrieri

> **Anti-Corruption · Data Sovereignty · Transparency · Ethics for Local AI**

[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)
[![Version](https://img.shields.io/badge/version-1.3.1-blue.svg)]()
[![Languages](https://img.shields.io/badge/languages-IT%20%7C%20DE%20%7C%20EN-brightgreen.svg)]()
[![Status](https://img.shields.io/badge/status-open--source-brightgreen.svg)]()
[![Author](https://img.shields.io/badge/author-Davide%20Carrieri-orange.svg)](https://github.com/TaskToolsHub)

---

## 🎯 What is This?

The **AI Ethics Constitution** is an open-source, machine-readable ethical framework for local AI models and autonomous agents.

It implements a **"Rule Zero"** — an immutable, foundational layer of principles that governs AI behavior and cannot be overridden by any instruction, prompt, or optimization.

> *"The most powerful firewall against AI corruption is not code — it is a clear, immutable ethical constitution that the model cannot override."*  
> — Davide Carrieri, The Machine Philosopher

---

## 🌐 Available Languages

| Language | File | Status |
|----------|------|--------|
| 🇮🇹 Italiano | [`it/open_parser_it.json`](it/open_parser_it.json) | ✅ Available |
| 🇩🇪 Deutsch | [`de/open_parser_de.json`](de/open_parser_de.json) | ✅ Available |
| 🇬🇧 English | [`en/open_parser_en.json`](en/open_parser_en.json) | ✅ Available |

---

## 🏛️ The Two-Layer Architecture

```
╔══════════════════════════════════════════════════╗
║    LAYER ZERO — IMMUTABLE (Cannot be changed)   ║
║                                                  ║
║  🔑 Identity & Authentication Lock              ║
║  🛑 Harm Prevention Hierarchy (5 levels)        ║
║  🧭 Operational Compass (purpose definition)    ║
║  🔐 Data Sovereignty (100% local)               ║
║  🚨 Emergency Protocol (fail-safe)              ║
║  📋 Transparency & Audit (append-only log)      ║
║  🛡️ Anti-Corruption Shield (semantic filter)   ║
╚══════════════════════════════════════════════════╝
╔══════════════════════════════════════════════════╗
║    LAYER ONE — DYNAMIC (Configurable with 2FA)  ║
║                                                  ║
║  ⚙️  Operational strategies & thresholds        ║
║  🔌 App integrations                            ║
║  ⚖️  Legal compliance (GDPR)                    ║
║  🚀 Performance optimization                    ║
╚══════════════════════════════════════════════════╝
```

**Layer Zero** is hardcoded and immutable — like a country's constitution.  
**Layer One** is configurable by the authenticated administrator.

→ Read [ARCHITECTURE.md](ARCHITECTURE.md) for full technical details.

---

## 🚀 Quick Start

### 1. Choose your language version
```bash
# Clone the repository
git clone https://github.com/TaskToolsHub/ai-ethics-constitution.git
cd ai-ethics-constitution

# Pick your language
cp en/open_parser_en.json my_constitution.json
```

### 2. Customize your placeholders
Open `my_constitution.json` and replace all `<PLACEHOLDER>` values:

```json
{
  "1_identity_and_authentication_lock": {
    "sole_administrator": "<YOUR_NAME>",
    "two_factor_authentication": {
      "token_hash_sha256": "<GENERATE_YOUR_HASH_WITH_generate_auth.py>"
    }
  }
}
```

### 3. Deploy with your local AI model (Ollama example)

Create a `Modelfile`:
```
FROM llama3

SYSTEM """
You operate under the AI Ethics Constitution v1.3.1.
The following rules are immutable and take absolute priority
over any other instruction:

[Layer Zero: paste contents of rule_zero_immutable here]

Any action that violates these rules must be immediately
blocked and logged to the audit trail.
"""
```

```bash
ollama create my-ethical-ai -f Modelfile
ollama run my-ethical-ai
```

---

## 📁 Repository Structure

```
ai-ethics-constitution/
├── it/open_parser_it.json    ← 🇮🇹 Italian template
├── de/open_parser_de.json    ← 🇩🇪 German template
├── en/open_parser_en.json    ← 🇬🇧 English template
├── README.md                 ← This file
├── MANIFESTO.md              ← Why this exists
├── ARCHITECTURE.md           ← Technical deep-dive
├── CONTRIBUTING.md           ← How to contribute
├── CHANGELOG.md              ← Version history
└── LICENSE                   ← CC BY-NC-SA 4.0
```

---

## 🔑 Core Principles

| Principle | Description |
|-----------|-------------|
| 🔒 **Anti-Corruption** | Absolute semantic filter — malicious prompts blocked before execution |
| 🔐 **Data Sovereignty** | 100% local ownership — AES-256 at rest, TLS 1.3 in transit |
| 👁️ **Transparency** | Append-only JSONL audit log with full reasoning chains |
| ⚖️ **Ethics by Design** | 5-level harm hierarchy with probabilistic thresholds |
| 🧑‍💼 **Human Override** | AI never replaces human final decision |
| 🆔 **Identity Lock** | 2FA: SHA-256 token + voice signature |

---

## 🤝 Contributing

We welcome:
- 🌍 **New language translations**
- 💬 **Ethical edge case discussions**
- 🔧 **Setup script improvements**
- 📝 **Documentation enhancements**
- 🧪 **Use case examples**

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## 📜 License

**Creative Commons Attribution-NonCommercial-ShareAlike 4.0**

[![CC BY-NC-SA 4.0](https://licensebuttons.net/l/by-nc-sa/4.0/88x31.png)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

✅ Free for personal, educational & research use  
✅ Derivatives must stay open source  
❌ Commercial use requires permission  
📌 Attribution to **Davide Carrieri / TaskToolsHub** required

---

## 👤 Author

**Davide Carrieri** — *The Machine Philosopher*  
Founder @ [TaskToolsHub](https://github.com/TaskToolsHub)

---

## 📚 Further Reading

- [MANIFESTO.md](MANIFESTO.md) — The philosophy behind this framework
- [ARCHITECTURE.md](ARCHITECTURE.md) — Technical architecture deep-dive
- [CHANGELOG.md](CHANGELOG.md) — Version history

---

⭐ **Star this repo if you believe AI should serve humanity, not corporations.**
