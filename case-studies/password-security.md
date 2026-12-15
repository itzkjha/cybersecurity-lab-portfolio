# Password salting and key derivation

## Objective

Show that salt selection changes derived values and that repeating the same derivation can verify a match.

## Scope

Synthetic in-memory bytes only; no recovered passwords, hashes, accounts or credential service. Newly developed demonstration, separate from historical coursework.

## Technical concepts

PBKDF2-HMAC-SHA256 derives bytes from input, salt and work factor. It is not reversible encryption. Salts distinguish records; they do not make weak passwords strong.

## Methodology

Run the Python suite. Derive from one synthetic input with two fixed fixture salts, assert different results, then repeat salt A and compare using hmac.compare_digest.

## Observed results

test_password_kdf_salt_and_verification passed. Different-salt outputs differed; repeated same-input/salt derivation matched. No derived values are printed.

## Defensive implications

Production storage needs a suitable password-hashing choice, per-record salts, measured work factor and operational controls such as rate limiting. Consult current guidance for the actual system.

## Evidence limitations

10,000 iterations is a fast test fixture, not a production recommendation. Fixed test salts are not a production salt-generation design. No cracking, timing or password-strength evaluation is claimed.

## References and diagram

[NIST SP 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html) and [Python hashlib](https://docs.python.org/3/library/hashlib.html). See the [source-based diagram](../docs/architecture.md#salting-and-key-derivation).
