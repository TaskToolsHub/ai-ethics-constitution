# 🤝 Contributing to the AI Ethics Constitution

Thank you for your interest in contributing! This is a living ethical framework — community input makes it stronger.

---

## 🌐 Ways to Contribute

### 1. 💬 Ethical Discussions
The most valuable contributions are **ethical edge cases** and **philosophical challenges**.

Open a [GitHub Discussion](../../discussions) to propose:
- Edge cases the harm hierarchy doesn't cover
- New principles for Layer Zero or Layer One
- Real-world scenarios where the framework needs clarification

### 2. 🌍 Translations
We currently have: 🇮🇹 Italian · 🇩🇪 German · 🇬🇧 English

To add a new language:
1. Fork the repository
2. Copy `en/open_parser_en.json`
3. Create `<lang_code>/open_parser_<lang_code>.json`
4. Translate all string values (keep JSON keys in English)
5. Open a Pull Request

### 3. 📝 Documentation Improvements
- Fix typos or unclear explanations
- Add real-world examples
- Improve the TUTORIAL or ARCHITECTURE docs

### 4. 🔧 Setup Scripts
Improve `setup/generate_auth.py` or add:
- Platform-specific scripts (Linux, macOS, Windows)
- Integration examples for Ollama, LM Studio, Jan
- Test scripts for verifying the 5 core behaviors

### 5. 🧪 Use Case Examples
Add examples in `examples/` showing how to adapt the framework for:
- Home assistant AI
- Medical reminder AI
- Educational AI
- Business productivity AI

---

## 📋 Pull Request Guidelines

1. **One change per PR** — keep it focused
2. **Describe the ethical reasoning** — not just what you changed, but *why*
3. **Keep personal data out** — use `<PLACEHOLDER>` format
4. **Respect the immutability principle** — Layer Zero changes require strong justification

---

## 🚫 What We Don't Accept

- Removal of any Layer Zero principle
- Changes that reduce user data sovereignty
- Additions that enable AI to replace human decision-making
- Commercial integrations that violate CC BY-NC-SA 4.0

---

## 🏛️ Governance

This project follows a **Founder-Steward model**:

- **Davide Carrieri** (founder) holds final decision rights on Layer Zero changes
- **Community** votes on Layer One improvements via Discussions
- **All contributors** are credited in CHANGELOG.md

---

## 📜 License Agreement

By contributing, you agree that your contributions will be licensed under **CC BY-NC-SA 4.0** — the same license as this project.

---

*"The most powerful AI governance is not regulation from above.  
It is architecture from within."*  
— Davide Carrieri
