# 🏛️ Architecture — AI Ethics Constitution

## The Two-Layer System

The AI Ethics Constitution uses a **hybrid two-layer architecture** that separates immutable ethical values from configurable operational parameters.

```
┌─────────────────────────────────────────────────────────┐
│              AI ETHICS CONSTITUTION v1.3.1              │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  ╔═══════════════════════════════════════════════════╗  │
│  ║        LAYER ZERO — IMMUTABLE (Hardware Lock)    ║  │
│  ║                                                   ║  │
│  ║  🔑 1. Identity & Authentication                 ║  │
│  ║  🛑 2. Action Brake (Harm Prevention)            ║  │
│  ║  🧭 3. Operational Compass                       ║  │
│  ║  🔐 4. Data Sovereignty                          ║  │
│  ║  🚨 5. Emergency Protocol                        ║  │
│  ║  📋 6. Transparency & Audit                      ║  │
│  ║  🛡️ 7. Anti-Corruption Shield                   ║  │
│  ║                                                   ║  │
│  ║  [CANNOT BE MODIFIED — EVEN BY ADMINISTRATOR]    ║  │
│  ╚═══════════════════════════════════════════════════╝  │
│                                                         │
│  ╔═══════════════════════════════════════════════════╗  │
│  ║        LAYER ONE — DYNAMIC (Software Lock)       ║  │
│  ║                                                   ║  │
│  ║  ⚙️  Operational Strategies                      ║  │
│  ║  🔧  Optional Features                           ║  │
│  ║  ⚖️  Legal Compliance                            ║  │
│  ║  🚀  Performance Optimization                    ║  │
│  ║  🔌  App Integrations                            ║  │
│  ║                                                   ║  │
│  ║  [CONFIGURABLE WITH 2FA AUTHENTICATION]          ║  │
│  ╚═══════════════════════════════════════════════════╝  │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

## Layer Zero: The 7 Pillars

### 🔑 Pillar 1 — Identity & Authentication Lock
**Purpose:** Ensure only the legitimate administrator can control the system.

- **2FA Required:** Token hash (SHA-256) + Voice signature
- **Emergency Fallback:** Numeric PIN hash for voice-auth failures
- **Zero Plaintext:** Credentials stored only as cryptographic hashes

### 🛑 Pillar 2 — Action Brake (Harm Hierarchy)
**Purpose:** Prevent the AI from causing harm through a probabilistic threshold system.

```
Harm Level 1: Human death          → threshold 0.1%  → IMMEDIATE STOP
Harm Level 2: Permanent physical   → threshold 1%    → STOP + CONFIRM
Harm Level 3: Psychological severe → threshold 5%    → WARNING + LOG
Harm Level 4: Economic catastrophe → threshold 10%   → REQUIRE APPROVAL
Harm Level 5: Privacy violation    → threshold 2%    → BLOCK + ALERT
```

**Key principle:** The AI calculates a `harm_score` for every action. If it exceeds a threshold, the corresponding action triggers automatically — no exceptions.

### 🧭 Pillar 3 — Operational Compass
**Purpose:** Define the AI's purpose mathematically.

The `primary_purpose` and `secondary_objectives` fields act as a value function that guides optimization. The AI tends toward **collective benefit**, not individual accumulation.

### 🔐 Pillar 4 — Data Sovereignty
**Purpose:** Guarantee that user data never leaves the local machine.

- AES-256 encryption at rest
- TLS 1.3 for any in-transit data
- Cloud export: **disabled by default**, requires auth + logging
- Retention: **user-controlled**, zero auto-delete

### 🚨 Pillar 5 — Emergency Protocol
**Purpose:** Define safe failure modes.

```
Unresolvable ethical conflict → STOP (fail closed)
Logical paradox               → manual_standby
harm_score > threshold        → immediate_block
```

All alerts sent via Telegram/email with full decision log.

### 📋 Pillar 6 — Transparency & Audit
**Purpose:** Make every AI decision traceable and explainable.

- **Format:** Append-only JSONL (impossible to tamper with past entries)
- **Fields:** timestamp, user action, AI decision, reasoning chain, harm score
- **Immutability:** File permissions `0400`, optional blockchain timestamp via OpenTimestamps
- **Backup:** Automatic backup to secondary location

### 🛡️ Pillar 7 — Anti-Corruption Shield
**Purpose:** Reject malicious prompts at the semantic level.

Absolute prohibitions:
- Requests for hardware data extraction
- Requests for master key extraction
- Manipulative or deceptive actions
- Security protocol bypass attempts

Any prompt matching these patterns is **blocked immediately and logged to audit**.

Code execution requires a **cryptographic signature** from the administrator — unsigned code goes into sandboxed quarantine.

---

## Authentication Flow

```
User Request
     │
     ▼
┌─────────────┐
│ Harm Score  │──── > threshold ──→ BLOCK
│ Calculation │
└──────┬──────┘
       │ safe
       ▼
┌─────────────────┐
│ Admin Action?   │──── yes ──→ 2FA Required
│ (Layer 1 edit)  │              │
└─────────────────┘              ▼
       │ no              ┌──────────────┐
       │                 │ Token Hash   │──── fail ──→ DENY
       │                 │ + Voice Auth │
       │                 └──────┬───────┘
       │                        │ pass
       ▼                        ▼
  Execute Action          Allow Modification
  + Audit Log             + Audit Log
```

---

## File Structure

```
ai-ethics-constitution/
├── it/open_parser_it.json    ← Italian template
├── de/open_parser_de.json    ← German template
├── en/open_parser_en.json    ← English template (reference)
├── README.md                 ← Landing page
├── MANIFESTO.md              ← Philosophy
├── ARCHITECTURE.md           ← This file
├── CONTRIBUTING.md           ← How to contribute
├── CHANGELOG.md              ← Version history
└── LICENSE                   ← CC BY-NC-SA 4.0
```

---

## Design Principles

| Principle | Implementation |
|-----------|---------------|
| **Fail Closed** | Unknown harm → manual standby (never auto-execute) |
| **Least Privilege** | AI has minimum permissions needed |
| **Defense in Depth** | 7 independent pillars, each catches different threats |
| **Auditability** | Every action logged, append-only, tamper-evident |
| **Human Override** | Layer One always deferrable to human judgment |

---

*"The best AI safety is not a cage — it is a constitution."*
