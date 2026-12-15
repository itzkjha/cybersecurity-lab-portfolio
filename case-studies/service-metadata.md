# Service metadata and vulnerability research

## Objective

Avoid unsupported CVE associations by making missing applicability evidence explicit.

## Scope

New synthetic service metadata and JSON examples; no real host, public target or external scan. The code is a small assertion fixture, not an advisory-matching engine.

## Technical concepts

Port, service label, product, affected component, version, platform and configuration are separate evidence fields. Applicability and exploitability are different conclusions.

## Methodology

Run the Python suite. Check empty confirmed-vulnerability data and unknown version/platform; compare unknown platform with an advisory requiring Windows. Independently round-trip synthetic metadata through JSON.

## Observed results

Two named methods passed: test_advisory_applicability_requires_more_than_port and test_metadata_json_roundtrip_and_no_inferred_vulnerabilities. No vulnerability was confirmed.

## Defensive implications

Record source/date/confidence and check authoritative affected conditions before communicating a finding. Unknown evidence should remain unknown, not be converted into a confirmed CVE list.

## Evidence limitations

CVE-2024-3566 concerns conditional Windows CreateProcess command injection; CVE-2013-2220 concerns the PHP Radius extension; CVE-2007-3205 needs careful parse_str context. None supports attaching a vulnerability to an arbitrary observed service. Only the simple unknown-evidence case is automated here.

## References and diagram

[NVD interpretation](https://nvd.nist.gov/vuln/Vulnerability-Detail-Pages), [SUSE CVE-2024-3566](https://www.suse.com/security/cve/CVE-2024-3566.html), [CVE-2013-2220 record](https://www.cve.org/CVERecord?id=CVE-2013-2220), [CVE-2007-3205 record](https://www.cve.org/CVERecord?id=CVE-2007-3205). See the [source-based diagram](../docs/architecture.md#advisory-applicability).
