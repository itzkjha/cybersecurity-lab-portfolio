# Current verification

Fresh execution passed all six Python test methods using synthetic inputs and loopback only. The separate documented SSH exercise and the new disposable Python runner both accepted the original signature and rejected the modified message. The runner prints only result status and removes temporary credentials. It is not included in the six unittest methods. No external targets were scanned.

All 13 technical diagrams across the portfolio were rendered and inspected in light/dark variants with Mermaid CLI 12.2.0 and a local headless browser. Hosted CI subsequently passed; GitHub-native Mermaid rendering remains a separate rendering check.

## Earlier recorded baseline


Fresh local execution on December 15, 2026 with Python 3.9.6 passed all six synthetic unittest tests. The temporary HTTP server bound to 127.0.0.1 only. No external systems were contacted by the tests.

The shell block in demonstrations/ssh-signing.md was separately executed using disposable Ed25519 credentials: the original message verified and the modified message was rejected. Temporary credentials were removed after the check. No private keys or signatures are included in the candidate.

Run `python3 -m unittest discover -s tests -v`. CI prepares this command with Python 3.12. Hosted CI subsequently passed; see [CI evidence](ci.md). These are bounded educational assertions, not a vulnerability assessment or production security certification.

## Reproduction boundaries

Commands match the included scripts and configuration. The results above describe recorded executions, not a new test run whenever this document changes. A fresh manual setup on a second computer remains unverified; hosted CI subsequently passed. Mermaid definitions were checked against implementation relationships; local light/dark rendering has been inspected; GitHub-native rendering remains unverified.

## Hosted publication verification

[Verify run](https://github.com/itzkjha/cybersecurity-lab-portfolio/actions/runs/49538458271) passed for `a98617c06e58f83a5e692d5f754febaf703c3da1`. All six safe synthetic Python test methods passed on the hosted runner. The disposable SSH exercise remains separately recorded local evidence; it is not a hosted workflow step.
