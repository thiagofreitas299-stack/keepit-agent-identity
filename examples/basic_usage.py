"""
keepit-agent-identity — Basic Usage Example
Part of the KEEPIT ecosystem: https://keepithub.com

This example demonstrates the core Phase 1 workflow:
1. Create an agent identity (GPG key pair)
2. Sign a message
3. Verify the signature
4. Export the public key
5. View the identity card

Requirements:
    pip install keepit-agent-identity
    # Also requires GnuPG: apt install gnupg / brew install gnupg
"""

import json
import sys
import os

# Allow running from the examples/ directory directly
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from agent_identity import AgentIdentity


def main():
    print("=" * 60)
    print("KEEPIT Agent Identity — Basic Usage Demo")
    print("https://keepithub.com")
    print("=" * 60)
    print()

    # -----------------------------------------------------------
    # Step 1: Create an agent identity
    # -----------------------------------------------------------
    print("[1/5] Creating agent identity...")
    print("      This generates a 4096-bit RSA GPG key pair.")
    print()

    agent = AgentIdentity(
        agent_name="demo-agent",
        email="demo-agent@keepithub.com"
    )

    fingerprint = agent.create_identity()
    print(f"      ✅ Identity created!")
    print(f"      Fingerprint: {fingerprint}")
    print()

    # -----------------------------------------------------------
    # Step 2: Sign a message
    # -----------------------------------------------------------
    print("[2/5] Signing a message...")

    message = (
        "I, demo-agent, authorize the execution of task #42 "
        "on behalf of KEEPIT at 2026-04-16T00:00:00Z."
    )
    print(f"      Message: {message[:60]}...")
    print()

    signature = agent.sign_message(message)
    print("      ✅ Message signed!")
    print(f"      Signature (first 100 chars): {signature[:100]}...")
    print()

    # -----------------------------------------------------------
    # Step 3: Verify the signature
    # -----------------------------------------------------------
    print("[3/5] Verifying signature...")

    is_valid = agent.verify_signature(message, signature)
    print(f"      ✅ Signature valid: {is_valid}")
    print()

    # Demonstrate tamper detection
    tampered_message = message + " [TAMPERED]"
    is_tampered_valid = agent.verify_signature(tampered_message, signature)
    print(f"      🔒 Tampered message rejected: {not is_tampered_valid}")
    print()

    # -----------------------------------------------------------
    # Step 4: Export the public key
    # -----------------------------------------------------------
    print("[4/5] Exporting public key...")

    public_key = agent.export_public_key()
    print("      ✅ Public key exported (first 200 chars):")
    print(f"      {public_key[:200]}...")
    print()
    print("      This key can be:")
    print("      - Shared with anyone who needs to verify your agent")
    print("      - Uploaded to a GPG keyserver")
    print("      - Embedded in a DID document (Phase 2 roadmap)")
    print()

    # -----------------------------------------------------------
    # Step 5: View the identity card
    # -----------------------------------------------------------
    print("[5/5] Identity card (JSON)...")

    card = agent.get_identity_card()
    # Truncate public key for display
    display_card = card.copy()
    display_card["keepit_agent_identity"] = {
        **card["keepit_agent_identity"],
        "public_key": card["keepit_agent_identity"]["public_key"][:100] + "..."
    }
    print(json.dumps(display_card, indent=2))
    print()

    # -----------------------------------------------------------
    # Done
    # -----------------------------------------------------------
    print("=" * 60)
    print("Demo complete!")
    print()
    print("Next steps:")
    print("  - Integrate AgentIdentity into your agent's startup sequence")
    print("  - Sign all outbound actions for accountability")
    print("  - Share your public key so others can verify your agent")
    print("  - Watch keepithub.com for Phase 2: DID on Solana")
    print("=" * 60)


if __name__ == "__main__":
    main()
