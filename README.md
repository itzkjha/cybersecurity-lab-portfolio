# Cybersecurity Lab Portfolio

[![Verify](https://github.com/itzkjha/cybersecurity-lab-portfolio/actions/workflows/verify.yml/badge.svg)](https://github.com/itzkjha/cybersecurity-lab-portfolio/actions/workflows/verify.yml)

**Security reasoning · Networking concepts · Python · OpenSSH**

An educational portfolio by Krishna Jha for cybersecurity, networking and IT support roles. Six case studies connect small, reproducible observations to defensive decisions while stating what the evidence cannot prove.

## Explore the case studies

| Study | Demonstration and defensive focus |
|---|---|
| [Linux security](case-studies/linux-security.md) | Local service observation and evidence boundaries |
| [SSH](case-studies/ssh-authentication.md) | Authentication, transport encryption and message signing |
| [Password security](case-studies/password-security.md) | Salts, key derivation and verification |
| [Steganography](case-studies/steganography.md) | Benign synthetic pixel-bit concealment |
| [Service research](case-studies/service-metadata.md) | Advisory applicability without unsupported CVE claims |
| [CTF reasoning](case-studies/ctf-reasoning.md) | New encoding fixture and defensive interpretation |

Historical CodePath learning is separate from these newly developed synthetic demonstrations. No professional penetration-testing or incident-response engagement is claimed.

## Reproduce

Requires Python 3.9+; tests use only its standard library. OpenSSH signing instructions separately require ssh-keygen with -Y support.

```sh
python3 -m unittest discover -s tests -v
```

Latest local verification recorded **six passing Python tests**. The separate disposable Ed25519 exercise accepted the original signature and rejected a modified message. See [verification](docs/verification.md) and [OpenSSH instructions](demonstrations/ssh-signing.md). [Hosted CI passed](https://github.com/itzkjha/cybersecurity-lab-portfolio/actions/runs/49538458271).

## Design and boundaries

`case-studies/` provides objective, scope, method, results and limits; `tests/` contains safe fixtures; `demonstrations/` contains SSH commands; `docs/` explains [evidence flow and five diagrams](docs/architecture.md), [technical notes](docs/technical-notes.md) and [CI](docs/ci.md).

The HTTP test binds only to 127.0.0.1. No external targets are scanned. Base64 is encoding, signing does not provide confidentiality, and a service response does not confirm a vulnerability. The 10,000-iteration KDF is a fast test fixture, not production guidance. Synthetic steganography does not promise secrecy or undetectability.

A useful next improvement is deeper original defensive automation with equally explicit evidence limits. No malware, restricted solutions, challenge flags or private credentials are included.

Author of original contributions: [Krishna Jha](https://github.com/itzkjha). [Attribution](THIRD_PARTY_NOTICES.md) · [License status](docs/license-status.md). Original contributions are [MIT licensed](LICENSE); third-party terms remain separate.

## Demonstration assets

[Rendered diagrams in light and dark themes](docs/diagrams.md). [Actual Python test output](assets/demonstrations/tests.txt). [SSH result](assets/demonstrations/ssh-verification.txt) · [Disposable verification runner](demonstrations/verify_ssh.py). Generated credentials and signatures are not published.

## Technical preview

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/diagrams/security-signature-dark.svg">
  <img src="assets/diagrams/security-signature-light.svg" alt="Original diagram of disposable signature verification and modified-message rejection">
</picture>
