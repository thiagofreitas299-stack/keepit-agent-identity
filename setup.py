"""
keepit-agent-identity
Cryptographic identity layer for AI agents.
Part of the KEEPIT ecosystem: https://keepithub.com
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="keepit-agent-identity",
    version="0.1.0",
    author="Thiago Fernandes de Freitas",
    author_email="thiago@keepithub.com",
    description="Cryptographic identity layer for AI agents — Part of the KEEPIT ecosystem",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/thiagofreitas299-stack/keepit-agent-identity",
    project_urls={
        "Homepage": "https://keepithub.com",
        "Bug Tracker": "https://github.com/thiagofreitas299-stack/keepit-agent-identity/issues",
        "Documentation": "https://keepithub.com/docs/agent-identity",
    },
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Security :: Cryptography",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.8",
    install_requires=[
        # GnuPG must be installed on the system (gpg command available).
        # No Python dependencies required for Phase 1.
        # Phase 2 (Solana DID) will add:
        # "solana>=0.30.0",
        # "anchorpy>=0.19.0",
        # "base58>=2.1.1",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-cov",
            "black",
            "flake8",
            "mypy",
        ],
        "solana": [
            # Phase 2 dependencies (not yet required)
            # "solana>=0.30.0",
            # "anchorpy>=0.19.0",
        ],
    },
    keywords=[
        "ai", "agents", "identity", "cryptography", "gpg",
        "did", "solana", "blockchain", "keepit", "verification"
    ],
    entry_points={
        "console_scripts": [
            # Phase 2 will add: keepit-identity = keepit_agent_identity.cli:main
        ],
    },
)
