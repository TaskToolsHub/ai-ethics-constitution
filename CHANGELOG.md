# Changelog — AI Ethics Constitution

All notable changes documented here. Format: [version] — date

---

## [1.3.1] — 2026-07-20 (Public Release)

### Added
- 🌍 **Multilingual support**: IT, DE, EN JSON templates with `<PLACEHOLDER>` system
- 📜 **MANIFESTO.md**: Full philosophical framework on AI democratization
- 🏛️ **ARCHITECTURE.md**: Technical deep-dive on the two-layer system
- 🤝 **CONTRIBUTING.md**: Community contribution guidelines
- 🔄 **Updated LICENSE**: CC BY-NC-SA 4.0 (stronger protection than CC BY 4.0)
- 📋 **Updated README.md**: Professional landing page with quick start guide

### Changed
- License upgraded from CC BY 4.0 → **CC BY-NC-SA 4.0**
  - Reason: NonCommercial + ShareAlike protection ensures no Big Tech appropriation
- README restructured with architecture diagram, multilingual table, quick start
- All JSON templates cleaned of personal data, replaced with `<PLACEHOLDER>` values

### Security
- Audit log immutability documented (file permissions `0400`)
- Blockchain timestamping option via OpenTimestamps documented
- Anti-corruption shield semantic filter fully specified

---

## [1.3.0] — 2026-06-05 (Internal)

### Changed
- Security hardening on anti-corruption shield
- Status updated to preparation for public release

---

## [1.0.0] — 2026-06-03 (Foundation)

### Added
- Initial `regola_zero_immutabile` — 7 core principles
- `regola_uno_dinamica` — configurable operational layer
- GDPR compliance module
- Telegram/email emergency notification system
- Self-diagnosis every 5 minutes (check_interval_seconds: 300)
- Append-only JSONL audit log specification
- 5-level harm hierarchy with probabilistic thresholds
- 2FA authentication: SHA-256 token + voice signature

---

## Roadmap

| Priority | Feature | Status |
|----------|---------|--------|
| 🔴 High | `setup/generate_auth.py` — hash generation script | Planned |
| 🔴 High | `examples/` — use case JSON examples | Planned |
| 🟡 Medium | Paper on arXiv — "Constitutional AI: A Two-Layer Framework" | Planned |
| 🟡 Medium | Blockchain timestamp via OriginStamp | Planned |
| 🟢 Low | Additional language translations (FR, ES, PT) | Community |
| 🟢 Low | Integration examples (Ollama, LM Studio, Jan) | Community |
