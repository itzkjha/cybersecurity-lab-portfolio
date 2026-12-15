# Synthetic security demonstrations

These are new educational demonstrations by Krishna Jha. They do not represent professional penetration testing or incident response. They use synthetic data and a loopback service, with no public target scanning.

- Service metadata identifies observations, not confirmed vulnerabilities. Product, version, platform, configuration and affected component must match an advisory before applicability can be established. The JSON example deliberately leaves unknown applicability unresolved.
- OpenSSH message signing demonstrates authenticity verification and tamper rejection. It is separate from SSH encrypted transport. Generate disposable keys locally and keep private keys outside any repository.
- Password derivation demonstrates per-record salt separation and verification using PBKDF2. Its 10,000 iteration setting is a fast test fixture, not a production security recommendation. Production parameters require current guidance and measurement.
- Pixel least-significant-bit encoding demonstrates hiding a benign message in a synthetic bitmap. It provides no confidentiality and is not a Steghide compatibility test.
- Base64 is reversible encoding, not encryption. The fixture is newly written and contains no course challenge flag.
- A local HTTP response and a synthetic JSON round trip establish only what their assertions check. They do not prove exploitability or host security.

Historical lab writeups remain separate private evidence. New demonstrations do not reproduce course solutions.

Advisory corrections: CVE-2024-3566 concerns Windows CreateProcess conditions; CVE-2013-2220 concerns the PHP Radius extension; CVE-2007-3205 has parse_str usage and interpretation caveats. None establishes a vulnerability in an arbitrary observed service.

References: [OpenSSH manuals](https://www.openssh.org/manual.html), [NIST password guidance](https://pages.nist.gov/800-63-4/sp800-63b.html), [NVD detail interpretation](https://nvd.nist.gov/vuln/Vulnerability-Detail-Pages), [SUSE CVE-2024-3566](https://www.suse.com/security/cve/CVE-2024-3566.html).

Run `python3 -m unittest discover -s tests -v` for six automated tests. Binding the loopback server requires local networking permission. The SSH positive and tamper-negative checks were performed separately with disposable credentials and are not included in those six tests.

The in-memory bitmap test does not validate a saved image file. Advisory matching beyond the unknown-evidence example is conceptual, not an implemented scanner. The six tests are six methods, not six professional assessments.
