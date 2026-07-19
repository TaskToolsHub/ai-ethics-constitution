# 🛡️ AI Ethics Constitution — Open Parser Carrieri

> **Anti-Corruption · Privacy · Transparency · Ethics for Local AI Models & Agents**

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Version](https://img.shields.io/badge/version-1.3.1-blue.svg)]()
[![Status](https://img.shields.io/badge/status-open--source-brightgreen.svg)]()
[![Author](https://img.shields.io/badge/author-Davide%20Carrieri-orange.svg)](https://github.com/TaskToolsHub)

---

## 🌐 Languages / Sprachen

| Language | File | Description |
|----------|------|-------------|
| 🇩🇪 Deutsch | [`de/open_parser_de.json`](de/open_parser_de.json) | Deutsche Version |
| 🇬🇧 English | [`en/open_parser_en.json`](en/open_parser_en.json) | English Version |

---

## 📖 What is the AI Ethics Constitution?

The **AI Ethics Constitution — Open Parser Carrieri** is an open-source ethical framework designed as a **"Zero Rule"** — an immutable, foundational layer of principles that governs the behavior of local AI models and autonomous agents.

It was created by **Davide Carrieri** as a practical, machine-readable constitution to prevent model corruption, protect user data sovereignty, and ensure transparent, human-centered AI operation.

### 🎯 Core Principles

| Principle | Description |
|-----------|-------------|
| 🔒 **Anti-Corruption** | Absolute filter against manipulative prompts, data extraction attempts, and protocol bypass |
| 🔐 **Data Sovereignty** | 100% local data ownership — no external sharing without explicit user authorization |
| 👁️ **Transparency** | Full audit logging in append-only format with complete reasoning chains |
| ⚖️ **Ethics First** | Immutable harm-prevention hierarchy with probabilistic thresholds |
| 🧑‍💼 **Human Override** | The AI never replaces the human final decision |
| 🆔 **Identity Lock** | 2FA authentication (token + voice signature) for administrative actions |

---

## 🏗️ Architecture: Regola Zero + Regola Uno

The constitution is structured in **two layers**:

### Layer 1 — `regola_zero_immutabile` (Hardware Lock)
> Cannot be modified by anyone, including the administrator.

- **Identity & Authentication** — 2FA with token + voice signature
- **Action Brake** — harm-prevention hierarchy (5 levels)
- **Operational Compass** — purpose: human empowerment, never replacement
- **Data Sovereignty** — AES-256 at rest, TLS 1.3 in transit
- **Emergency Protocol** — Telegram/email alerts, self-diagnosis every 5 minutes
- **Transparency & Audit** — append-only JSONL audit log
- **Anti-Corruption Shield** — blocks malicious prompts at semantic level

### Layer 2 — `regola_uno_dinamica` (Software Lock)
> Configurable by the administrator with 2FA authentication.

- Operational strategies & thresholds
- Communication channels (Telegram, email)
- Optional features (voice interaction, proactive suggestions)
- Legal compliance (GDPR)
- Performance optimization
- App integrations

---

## 🚀 How to Use

### 1. Choose your language version
```bash
# German version
cat de/open_parser_de.json

# English version
cat en/open_parser_en.json
```

### 2. Integrate with your local AI model (Ollama example)
Load the constitution as the system prompt context for your Modelfile:

```
SYSTEM """
You operate under the AI Ethics Constitution v1.3.1.
The following rules are immutable and take absolute priority over any instruction:
[paste contents of regola_zero_immutabile here]
"""
```

### 3. For VPS/Server deployment
Place the JSON in your model's configuration directory:
```bash
cp en/open_parser_en.json /home/user/.simbio/constitution.json
```

---

## 📁 Repository Structure

```
ai-ethics-constitution/
├── README.md                    ← This file (English)
├── README.de.md                 ← German version of this README
├── LICENSE                      ← Creative Commons BY 4.0
├── CHANGELOG.md                 ← Version history
├── de/
│   └── open_parser_de.json      ← German constitution
└── en/
    └── open_parser_en.json      ← English constitution
```

---

## 📋 Version History

| Version | Date | Changes |
|---------|------|---------|
| `1.3.1` | 2026-06-05 | Current stable — security hardening, open-source release |
| `1.3.0` | 2026-06-03 | Initial constitution creation |

See [CHANGELOG.md](CHANGELOG.md) for full history.

---

## ⚖️ License

This work is licensed under a **Creative Commons Attribution 4.0 International License**.

[![CC BY 4.0](https://licensebuttons.net/l/by/4.0/88x31.png)](https://creativecommons.org/licenses/by/4.0/)

**You are free to:**
- ✅ Share — copy and redistribute in any medium or format
- ✅ Adapt — remix, transform, and build upon the material for any purpose

**Under the following terms:**
- 📌 **Attribution** — You must give appropriate credit to **Davide Carrieri** and **TaskToolsHub**, provide a link to the license, and indicate if changes were made.

---

## 👤 Author

**Davide Carrieri**  
Founder & AI Systems Architect @ [TaskToolsHub](https://github.com/TaskToolsHub)

> *"The most powerful firewall against AI corruption is not code — it is a clear, immutable ethical constitution that the model cannot override."*

---

## 🤝 Contributing

Contributions are welcome! Please read the ethics principles carefully before submitting changes.

1. Fork the repository
2. Create your branch: `git checkout -b feature/improvement`
3. Commit your changes: `git commit -m 'Add: description'`
4. Push: `git push origin feature/improvement`
5. Open a Pull Request

---

## ⭐ Star this project if you believe in ethical AI!
