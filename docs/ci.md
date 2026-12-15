# Continuous integration status

[Workflow source](../.github/workflows/verify.yml). This is prepared configuration, not a hosted pass. No badge implies success.

## Actual job

Python 3.12 runs python3 -m unittest discover -s tests -v. The HTTP fixture binds to loopback only; the manual OpenSSH exercise is not in CI.

The job uses ubuntu-24.04, a 20-minute timeout, contents: read, push/pull_request/workflow_dispatch triggers and checkout with persist-credentials: false. No deployment, signing secret or publication step exists. Python 3.12/Ubuntu execution is configured, not locally proven by the macOS Python 3.9.6 results.

## Immutable action references

- actions/checkout v7.0.1: `3d3c42e5aac5ba805825da76410c181273ba90b1` ([official release](https://github.com/actions/checkout/releases/tag/v7.0.1)).
- actions/setup-python v7.1.0: `6d4fd22b20465ccc0f7354476588e8df7c9ca0e0` ([official release](https://github.com/actions/setup-python/releases/tag/v7.1.0)).

Pins were rechecked against official tag commits. Their definitions use Node 24, so a compatible current hosted runner is required; self-hosted runners need their own compatibility review. Local YAML/structural validation checks permissions, triggers, pin format and steps, but does not emulate GitHub or prove action internals. actionlint was unavailable. No remote workflow was created or triggered.

[Hosted runner reference](https://docs.github.com/en/actions/reference/runners/github-hosted-runners) · [Ubuntu 24.04 image tools](https://github.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2404-Readme.md).
