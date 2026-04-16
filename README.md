# keepit-agent-identity

> **Part of the [KEEPIT](https://keepithub.com) ecosystem**

---

## The Problem

AI agents have no verifiable identity.

Every day, millions of AI agents send messages, sign transactions, execute code, and take actions on behalf of humans — and there is **no way to verify who or what they actually are**. Any agent can claim to be any other agent. There is no chain of trust, no accountability, no audit trail.

This isn't a hypothetical risk. It's the foundation AI infrastructure is being built on right now.

---

## The Solution: KEEPIT Agent Identity Layer

`keepit-agent-identity` provides a cryptographic identity layer for AI agents, starting with GPG-based key pairs and evolving into fully decentralized identifiers (DIDs) on Solana.

Each agent gets:
- ✅ A unique cryptographic identity (GPG key)
- ✅ The ability to sign messages and actions
- ✅ Verifiable signatures anyone can check
- ✅ Exportable public keys for distribution

---

## Quickstart

```python
from keepit_agent_identity import AgentIdentity

# Create a new agent identity
agent = AgentIdentity(agent_name="my-agent", email="agent@example.com")
agent.create_identity()

# Sign a message
signature = agent.sign_message("I authorize this transaction")

# Verify a signature
is_valid = agent.verify_signature("I authorize this transaction", signature)
print(f"Valid: {is_valid}")  # True

# Export public key for sharing
pubkey = agent.export_public_key()
```

---

## Reference GPG Key

The KEEPIT project reference key:

```
540BA5D6597580614CD68E753BBB4888BB18C925
```

This key is used to sign official KEEPIT releases and agent identity bootstraps.

---

## Roadmap

| Phase | Status | Description |
|-------|--------|-------------|
| **Phase 1 — GPG** | 🟢 Active | Local GPG key pairs for agent signing |
| **Phase 2 — DID Solana** | 🔵 Planned | Decentralized identifiers on Solana blockchain |
| **Phase 3 — Trust Score** | 🔵 Planned | On-chain reputation and trust scoring for agents |

### Phase 1: GPG Identity (Current)
Each agent creates a GPG key pair. Messages are signed locally. Public keys can be shared and verified by anyone with GPG tooling.

### Phase 2: DID on Solana (Next)
Agent identities will be anchored to the Solana blockchain via W3C DID standard (`did:sol:<pubkey>`). This enables:
- Decentralized resolution (no central authority)
- On-chain identity proofs
- Cross-platform identity portability

### Phase 3: Trust Score
Agents build reputation over time through:
- Verified action history
- Peer attestations
- Behavioral consistency scoring
- Staking mechanisms for accountability

---

## Installation

```bash
pip install keepit-agent-identity
```

Or from source:

```bash
git clone https://github.com/thiagofreitas299-stack/keepit-agent-identity.git
cd keepit-agent-identity
pip install -e .
```

**Requirements:**
- Python 3.8+
- GnuPG installed (`apt install gnupg` / `brew install gnupg`)

---

## Why KEEPIT?

The internet solved identity for humans (SSL, OAuth, PKI). We're solving identity for agents.

> "An agent without a verifiable identity is just noise. KEEPIT gives agents a voice they can prove is theirs."

Visit [keepithub.com](https://keepithub.com) to learn more about the KEEPIT ecosystem.

---

## License

MIT © Thiago Fernandes de Freitas 2026

---

*Part of the KEEPIT ecosystem — building trust infrastructure for the AI age.*
