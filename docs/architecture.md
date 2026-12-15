# Evidence flow and security diagrams

The demonstrations use Python's standard library and disposable OpenSSH keys. Each figure separates a measured observation from an interpretation. No diagram represents an external scan or professional engagement. The diagrams were checked against test methods and SSH commands; local light/dark exports have been rendered and inspected; GitHub-native rendering remains unverified.

## Local service observation

```mermaid
flowchart LR
    Client["Test socket"] -->|HTTP request on 127.0.0.1| Server["Temporary local HTTP server"]
    Server -->|response bytes| Obs["Assert status contains 200"]
    Obs --> Limit["Observation only; no vulnerability confirmed"]
    classDef focus stroke:#0891b2,stroke-width:2px;
    class Obs,Limit focus;
```

The socket binds to a server on a dynamically allocated loopback port. A returned status is not an inventory, scan or exploitability test. The server is shut down after the test.

## Digital signature verification

```mermaid
flowchart LR
    Key["Disposable private key"] --> Sign["Sign original message in portfolio-demo namespace"]
    Msg["Synthetic message"] --> Sign
    Sign --> Sig["Detached signature"]
    Pub["Trusted allowed_signers public key + identity"] --> Verify["ssh-keygen -Y verify"]
    Sig --> Verify
    Msg --> Verify
    Verify --> Good["Original accepted"]
    Changed["Modified message; same signature"] --> Bad["Verification rejected"]
```

Verification also checks the same namespace and synthetic identity. Public-key trust is an input, not something a signature creates. No confidentiality or encrypted network transport is demonstrated.

## Salting and key derivation

```mermaid
flowchart TD
    P["Same synthetic input bytes"] --> A["PBKDF2-HMAC-SHA256; salt A; 10000 iterations"]
    P --> B["PBKDF2-HMAC-SHA256; salt B; 10000 iterations"]
    A --> KA["Derived bytes A"]
    B --> KB["Derived bytes B"]
    KA --> Diff["Assert A differs from B"]
    KB --> Diff
    A --> Repeat["Repeat same input and salt A"]
    Repeat --> Equal["compare_digest verifies equality"]
```

Fixed synthetic salts make the test reproducible. Real systems require an appropriate per-record salt strategy and measured work factor. 10,000 iterations is a quick fixture, not production guidance. No credential database or attack-resistance benchmark is built.

## Synthetic steganography

```mermaid
flowchart LR
    Note["Original benign bytes + length prefix"] --> Bits["Most-significant-bit-first bit stream"]
    Bits --> Embed["Replace low bit of synthetic pixel bytes"]
    Embed --> Extract["Read low bits in the same order"]
    Extract --> Check["Reassemble bytes; assert payload equality"]
```

A 32 by 32 RGB buffer is synthesized in memory. The test checks a 54-byte BMP header construction and altered pixel bytes, but does not write/reopen an image file or prove decoder compatibility. Lossy conversion can destroy the payload. No encryption or undetectability is established.

## Advisory applicability

```mermaid
flowchart TD
    Port["Port or service observation"] --> Metadata["Product, component, version, platform, configuration"]
    Metadata --> Known{"Required evidence known?"}
    Known -->|no| Unknown["Applicability unresolved; no confirmed CVEs"]
    Known -->|yes| Compare["Compare authoritative affected conditions"]
    Compare --> Match{"Conditions match?"}
    Match -->|no| NotShown["This advisory not established as applicable"]
    Match -->|yes| Review["Candidate applicability; authorized verification still needed"]
```

The test exercises only the unknown-platform/version branch using synthetic data. The rest is an interpretation framework, not executed automated advisory matching. Port numbers and banner strings alone do not establish exploitability.
