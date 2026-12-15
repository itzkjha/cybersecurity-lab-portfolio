# Continuous integration

[Workflow source](../.github/workflows/verify.yml) · [Verified hosted run](https://github.com/itzkjha/cybersecurity-lab-portfolio/actions/runs/49538458271)

The initial hosted Verify run passed on December 15, 2026 for commit `a98617c06e58f83a5e692d5f754febaf703c3da1`. All six safe synthetic Python test methods passed on the hosted runner. The disposable SSH exercise remains separately recorded local evidence; it is not a hosted workflow step.

## Configured job

`python3 -m unittest discover -s tests -v` with Python 3.12.

The workflow uses ubuntu-24.04, a 20-minute timeout, contents: read, push/pull_request/workflow_dispatch triggers and checkout with persist-credentials: false. It does not deploy or distribute release binaries and needs no repository secrets. Documentation updates can produce later runs; use the live Actions page for current status.

## Immutable action references

- actions/checkout v7.0.1: `3d3c42e5aac5ba805825da76410c181273ba90b1` ([official release](https://github.com/actions/checkout/releases/tag/v7.0.1)).
- actions/setup-python v7.1.0: `6d4fd22b20465ccc0f7354476588e8df7c9ca0e0` ([official release](https://github.com/actions/setup-python/releases/tag/v7.1.0)).


The immutable references were verified against the official action repositories before publication. The actual hosted run established runner and tool compatibility for this execution; self-hosted runners require their own review.
