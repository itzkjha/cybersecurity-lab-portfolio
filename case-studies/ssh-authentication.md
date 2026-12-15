# SSH authentication, encryption and signing

## Objective

Demonstrate message authenticity and tamper detection while separating SSH protocol concepts.

## Scope

A newly developed local Ed25519 signing exercise with disposable credentials; no SSH server connection or encrypted file transfer is established.

## Technical concepts

SSH transport confidentiality/integrity, host authentication, user authentication, trusted public keys and detached signatures serve different roles. A valid signature does not hide the message.

## Methodology

Follow demonstrations/ssh-signing.md: generate a disposable key, create an allowed_signers entry, sign an original message in the portfolio-demo namespace, verify it, then verify a modified message against the same signature.

## Observed results

Step 7 accepted the original message and rejected the modified message. Both outcomes are expected. Private keys and generated signatures are not repository assets.

## Defensive implications

Protect long-lived private keys and validate host/public-key identity through a trusted process. A correct signature check is useful only with appropriate key trust and namespace/identity checks.

## Evidence limitations

No session encryption, server configuration, key rotation, passphrase-protected production key or attack-resistance benchmark is tested. The empty passphrase belongs only to the disposable fixture.

## References and diagram

[OpenSSH manuals](https://www.openssh.org/manual.html) and [ssh-keygen](https://man.openbsd.org/ssh-keygen). See the [source-based diagram](../docs/architecture.md#digital-signature-verification).
