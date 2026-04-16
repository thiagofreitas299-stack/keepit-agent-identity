"""
keepit-agent-identity — AgentIdentity
Part of the KEEPIT ecosystem: https://keepithub.com

Provides cryptographic identity for AI agents using GPG key pairs.
Agents can create identities, sign messages, verify signatures,
and export their public keys for distribution.

Reference GPG Key: 540BA5D6597580614CD68E753BBB4888BB18C925
"""

import subprocess
import tempfile
import os
import json
from datetime import datetime
from typing import Optional


class AgentIdentity:
    """
    Cryptographic identity layer for AI agents.

    Phase 1 (current): GPG-based key pair per agent.
    Phase 2 (roadmap): DID on Solana — see did_stub.py
    Phase 3 (roadmap): Trust Score on-chain.

    Usage:
        agent = AgentIdentity("my-agent", "agent@example.com")
        agent.create_identity()
        sig = agent.sign_message("hello world")
        assert agent.verify_signature("hello world", sig)
    """

    KEEPIT_REFERENCE_KEY = "540BA5D6597580614CD68E753BBB4888BB18C925"

    def __init__(self, agent_name: str, email: str, gpg_home: Optional[str] = None):
        """
        Initialize agent identity.

        Args:
            agent_name: Human-readable name for this agent.
            email: Email address associated with the identity.
            gpg_home: Optional custom GPG home directory.
                      Defaults to a temporary directory per-instance.
        """
        self.agent_name = agent_name
        self.email = email
        self._gpg_home = gpg_home or tempfile.mkdtemp(prefix="keepit_agent_")
        self._key_fingerprint: Optional[str] = None
        self._created_at: Optional[str] = None

        # Ensure GPG home has correct permissions
        os.chmod(self._gpg_home, 0o700)

    def create_identity(self) -> str:
        """
        Generate a new GPG key pair for this agent.

        Creates a 4096-bit RSA key pair stored in the agent's GPG keyring.
        The fingerprint is stored for future signing/verification operations.

        Returns:
            str: The fingerprint of the newly created key.

        Raises:
            RuntimeError: If GPG key generation fails.
        """
        batch_params = f"""
%echo Generating KEEPIT Agent Identity for {self.agent_name}
Key-Type: RSA
Key-Length: 4096
Subkey-Type: RSA
Subkey-Length: 4096
Name-Real: {self.agent_name}
Name-Email: {self.email}
Name-Comment: KEEPIT Agent Identity
Expire-Date: 0
%no-protection
%commit
%echo Key generation complete
"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.batch', delete=False) as f:
            f.write(batch_params)
            batch_file = f.name

        try:
            result = subprocess.run(
                ["gpg", "--homedir", self._gpg_home, "--batch", "--gen-key", batch_file],
                capture_output=True, text=True, timeout=120
            )
            if result.returncode != 0:
                raise RuntimeError(f"GPG key generation failed:\n{result.stderr}")
        finally:
            os.unlink(batch_file)

        # Retrieve the fingerprint
        fingerprint = self._get_fingerprint()
        self._key_fingerprint = fingerprint
        self._created_at = datetime.utcnow().isoformat() + "Z"

        return fingerprint

    def sign_message(self, message: str) -> str:
        """
        Sign a message with this agent's private key.

        Args:
            message: The plaintext message to sign.

        Returns:
            str: The ASCII-armored detached signature.

        Raises:
            RuntimeError: If no identity exists or signing fails.
        """
        if not self._key_fingerprint:
            raise RuntimeError(
                "No identity found. Call create_identity() first."
            )

        result = subprocess.run(
            [
                "gpg", "--homedir", self._gpg_home,
                "--armor", "--detach-sign",
                "--local-user", self._key_fingerprint,
                "--output", "-",
                "-"
            ],
            input=message, capture_output=True, text=True, timeout=30
        )

        if result.returncode != 0:
            raise RuntimeError(f"Signing failed:\n{result.stderr}")

        return result.stdout

    def verify_signature(self, message: str, signature: str) -> bool:
        """
        Verify a signature against this agent's public key.

        Args:
            message: The original plaintext message.
            signature: The ASCII-armored detached signature to verify.

        Returns:
            bool: True if the signature is valid, False otherwise.
        """
        if not self._key_fingerprint:
            raise RuntimeError(
                "No identity found. Call create_identity() first."
            )

        with tempfile.NamedTemporaryFile(mode='w', suffix='.sig', delete=False) as sig_file:
            sig_file.write(signature)
            sig_path = sig_file.name

        try:
            result = subprocess.run(
                [
                    "gpg", "--homedir", self._gpg_home,
                    "--verify", sig_path, "-"
                ],
                input=message, capture_output=True, text=True, timeout=30
            )
            return result.returncode == 0
        finally:
            os.unlink(sig_path)

    def export_public_key(self) -> str:
        """
        Export the agent's public key in ASCII-armored format.

        The exported key can be shared publicly, imported into other
        keyrings, uploaded to keyservers, or anchored to a DID document
        (Phase 2 roadmap).

        Returns:
            str: ASCII-armored public key block.

        Raises:
            RuntimeError: If no identity exists or export fails.
        """
        if not self._key_fingerprint:
            raise RuntimeError(
                "No identity found. Call create_identity() first."
            )

        result = subprocess.run(
            [
                "gpg", "--homedir", self._gpg_home,
                "--armor", "--export", self._key_fingerprint
            ],
            capture_output=True, text=True, timeout=30
        )

        if result.returncode != 0 or not result.stdout.strip():
            raise RuntimeError(f"Public key export failed:\n{result.stderr}")

        return result.stdout

    def get_identity_card(self) -> dict:
        """
        Return a JSON-serializable identity card for this agent.

        Contains agent metadata, fingerprint, and public key.
        Suitable for embedding in agent manifests or DID documents.

        Returns:
            dict: Identity card with agent metadata and cryptographic material.
        """
        return {
            "keepit_agent_identity": {
                "version": "0.1.0",
                "agent_name": self.agent_name,
                "email": self.email,
                "fingerprint": self._key_fingerprint,
                "created_at": self._created_at,
                "public_key": self.export_public_key(),
                "ecosystem": "KEEPIT",
                "reference_key": self.KEEPIT_REFERENCE_KEY,
                "did_phase": "pending",  # Phase 2: will be did:sol:<pubkey>
            }
        }

    def _get_fingerprint(self) -> str:
        """Internal: retrieve the fingerprint of the most recently created key."""
        result = subprocess.run(
            [
                "gpg", "--homedir", self._gpg_home,
                "--list-keys", "--with-colons",
                f"{self.agent_name} <{self.email}>"
            ],
            capture_output=True, text=True, timeout=30
        )

        for line in result.stdout.splitlines():
            if line.startswith("fpr:"):
                return line.split(":")[9]

        raise RuntimeError("Could not retrieve key fingerprint after generation.")
