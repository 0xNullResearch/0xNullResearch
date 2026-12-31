![0xNull — Information Security Specialist](assets/banner.svg)

<p align="center">
  <a href="#engineering-evidence">Engineering evidence</a> ·
  <a href="#selected-work">Selected work</a> ·
  <a href="#capabilities">Capabilities</a> ·
  <a href="#operating-principles">Operating principles</a>
</p>

## Engineering evidence

![Verified engineering metrics, public commit activity, and defensive workflow](assets/dashboard.svg?v=20261231010123)

<sub>Public repository metrics are refreshed weekly through the official GitHub API. The scheduled workflow updates the SVG only when metrics change and uses no third-party statistics service.</sub>

## `whoami`

I’m **0xNull**, an **Information Security Specialist** working across defensive operations, infrastructure, and security automation.

I investigate security events, build reproducible defensive tools, and turn findings into tested remediation steps. Public work is organized around technical artifacts: source code, tests, safe defaults, and documented evidence.

| Track | Practical background | Deliverables |
| :--- | :--- | :--- |
| **Security operations** | Kaspersky KUMA, KATA, KES, KESL; event analysis and response; vulnerability-remediation support | Investigation notes, detection context, remediation validation |
| **Infrastructure** | Active Directory, Group Policy, accounts and access rights, virtual machines, foundational Bash | Isolated labs, access configuration, operating instructions |
| **Automation** | Python, C#, PowerShell, MySQL, Robin RPA; scheduling, logging, error handling | **10+ documented workflows** with testing and knowledge transfer |

Topic tags describe hands-on background at different depths, not a claim of expert-level mastery in every tool.

## Selected work

### [Security Lab](https://github.com/0xNullResearch/security-lab)

Reproducible AppSec tooling for explicitly authorized review. Single-target and batch audits detect HTTP security-header regressions locally and in CI without executing response content.

[![Version: 1.3.0](https://img.shields.io/badge/Version-1.3.0-1267ed)](https://github.com/0xNullResearch/security-lab/releases/tag/v1.3.0)
[![CI](https://github.com/0xNullResearch/security-lab/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/0xNullResearch/security-lab/actions/workflows/ci.yml)
[![Code Scanning](https://github.com/0xNullResearch/security-lab/actions/workflows/code-scanning.yml/badge.svg?branch=main)](https://github.com/0xNullResearch/security-lab/actions/workflows/code-scanning.yml)
[![Tests: 109 passed](https://img.shields.io/badge/Tests-109_passed-1267ed)](https://github.com/0xNullResearch/security-lab/tree/main/tests)
[![Coverage: 91% branch](https://img.shields.io/badge/Branch_coverage-91%25-1267ed)](https://github.com/0xNullResearch/security-lab/releases/tag/v1.3.0)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-050e20?logo=python&logoColor=7fb3ff)](https://www.python.org/)
[![Runtime: stdlib](https://img.shields.io/badge/Runtime-stdlib_only-050e20)](https://github.com/0xNullResearch/security-lab/blob/main/tools/http_headers_audit.py)

| Artifact | What it demonstrates | Verification |
| :--- | :--- | :--- |
| [HTTP header audit](https://github.com/0xNullResearch/security-lab/blob/main/tools/http_headers_audit.py) | URL validation, DNS/IP policy, redirect revalidation, TLS verification, bounded responses, semantic header and cookie analysis | **109-test repository suite**, **91% branch coverage**, Python 3.11–3.13 CI |
| [Batch regression audits](https://github.com/0xNullResearch/security-lab/blob/main/tools/batch_audit.py) | 1–64 targets, bounded concurrency, ordered aggregate JSON, per-target error isolation, and independent SARIF reports | Operational-failure, collision, ordering, and SARIF-schema regression tests |
| [SARIF + GitHub Action](https://github.com/0xNullResearch/security-lab/blob/main/action.yml) | SARIF 2.1.0, deterministic fingerprints, expiring baselines, escaped Step Summary, optional artifacts, and preserved threshold exit codes | Runs `52873914778` and `52873914881` passed; trusted-main upload and downloaded reports verified |
| [Loopback defensive demo](https://github.com/0xNullResearch/security-lab/blob/main/docs/local-demo.md) | Insecure and hardened routes, Nginx baseline, and real JSON/SARIF artifacts | Official OASIS schema validation; hardened route retains one informational observation |
| [Findings baselines](https://github.com/0xNullResearch/security-lab/blob/main/tools/findings_baseline.py) | Exact target binding, expiration, atomic writes, size limits, and new/resolved/changed/unchanged diffs | Regression tests for malformed, expired, oversized, and tampered baselines |
| [Offline test suite](https://github.com/0xNullResearch/security-lab/tree/main/tests) | Deterministic coverage through local HTTP servers; no external target required | Ruff, Zizmor, pip-audit, Dependency Review, wheel installation, and both console entrypoints passing |
| [v1.3.0 release evidence](https://github.com/0xNullResearch/security-lab/releases/tag/v1.3.0) | Batch audits, CI regression reports, semantic checks, security boundaries, and upgrade examples | Immutable release from verified merge commit `b82fd8b` |
| [Lab report template](https://github.com/0xNullResearch/security-lab/blob/main/docs/lab-report-template.md) | Scope, evidence, remediation, and retest documentation | Markdown review |
| [Mobile research baseline](https://github.com/0xNullResearch/security-lab/blob/main/mobile/README.md) | Isolated Android research environment and data-handling checklist | Manual, version-dependent |

**Quick start**

```bash
git clone https://github.com/0xNullResearch/security-lab.git
cd security-lab
python3 tools/http_headers_audit.py https://example.com --json
```

### [Defensive Runbooks](https://github.com/0xNullResearch/defensive-runbooks)

Operational guidance for owned infrastructure and isolated labs, with explicit preflight, validation, limitations, and rollback. Each document separates executed checks from untested boundaries.

[![Version: 1.0.0](https://img.shields.io/badge/Version-1.0.0-1267ed)](https://github.com/0xNullResearch/defensive-runbooks/releases/tag/v1.0.0)
[![Documentation CI](https://github.com/0xNullResearch/defensive-runbooks/actions/workflows/documentation-ci.yml/badge.svg?branch=main)](https://github.com/0xNullResearch/defensive-runbooks/actions/workflows/documentation-ci.yml)
[![Lab Validation](https://github.com/0xNullResearch/defensive-runbooks/actions/workflows/lab-validation.yml/badge.svg?branch=main)](https://github.com/0xNullResearch/defensive-runbooks/actions/workflows/lab-validation.yml)

| Artifact | Security boundary | Status |
| :--- | :--- | :--- |
| [VPS initial hardening](https://github.com/0xNullResearch/defensive-runbooks/blob/main/runbooks/vps-initial-hardening.md) | Key-only SSH, non-root administration, UFW, Fail2ban, unattended updates | Ephemeral Ubuntu path passed, including negative logins and rollback; provider recovery untested |
| [Traefik without Docker socket](https://github.com/0xNullResearch/defensive-runbooks/blob/main/runbooks/traefik-file-provider.md) | File provider, pinned images, dropped capabilities, read-only root filesystem, kernel `NoNewPrivs=1` | Local container path passed; ACME staging, DNS, renewal, and production untested |
| [Lab validation evidence](https://github.com/0xNullResearch/defensive-runbooks/blob/main/docs/lab-validation.md) | Synthetic credentials, loopback-only routing, immutable runners, explicit evidence boundaries | Scoped run `52732560851` passed |
| [Defensive web review](https://github.com/0xNullResearch/defensive-runbooks/blob/main/checklists/defensive-web-review.md) | Input, SSRF, sessions, authorization, files, browser controls, evidence | Scope-dependent checklist |

## Capabilities

| Security engineering | Defensive operations | Research focus |
| :--- | :--- | :--- |
| Python 3.11+ · stdlib tooling | KUMA · KATA · KES · KESL | OWASP Top 10 · HTTP controls |
| Pytest · Ruff · coverage · pip-audit | Security-event investigation | Authentication and authorization review |
| PowerShell · C# · MySQL | Active Directory · GPO · VMs | Static and dynamic analysis in isolated labs |
| GitHub Actions · SARIF · failure thresholds | OpenSSH · UFW · Fail2ban · Traefik | Networking · cryptography · MITRE ATT&CK |

### Toolbox

![Kaspersky](https://img.shields.io/badge/KUMA_·_KATA_·_KES_·_KESL-050e20?style=flat&logo=kaspersky&logoColor=7fb3ff)
![Active Directory](https://img.shields.io/badge/Active_Directory_·_GPO-050e20?style=flat&logo=windows&logoColor=7fb3ff)
![Python](https://img.shields.io/badge/Python-050e20?style=flat&logo=python&logoColor=7fb3ff)
![C#](https://img.shields.io/badge/C%23-050e20?style=flat&logo=dotnet&logoColor=7fb3ff)
![PowerShell](https://img.shields.io/badge/PowerShell-050e20?style=flat&logo=powershell&logoColor=7fb3ff)
![MySQL](https://img.shields.io/badge/MySQL-050e20?style=flat&logo=mysql&logoColor=7fb3ff)
![Linux](https://img.shields.io/badge/Linux-050e20?style=flat&logo=linux&logoColor=7fb3ff)
![Git](https://img.shields.io/badge/Git-050e20?style=flat&logo=git&logoColor=7fb3ff)

## Learning and verification

| Type | Record |
| :--- | :--- |
| **Vendor certification** | Fortinet NSE 1 Certified in Cybersecurity |
| **Completed courses** | Fortinet Cybersecurity and Cloud Fundamentals 1.0 · IBM SkillsBuild Cybersecurity Fundamentals · Kaspersky Academy Cyber Hygiene |

Courses and certifications are deliberately labeled as different achievements. Issuer records and original evidence are maintained separately from the public engineering profile.

## Operating principles

- **Authorized targets only:** own systems, dedicated labs, and platforms with explicit rules.
- **Evidence over claims:** observations, hypotheses, and limitations remain separate.
- **Safe by default:** no secrets in Git, synthetic credentials, bounded network behavior, and isolated execution.
- **Remediation is part of the work:** every exercise should end with a fix, retest, cleanup, and documentation.

<sub>0xNull // Understand. Verify. Document.</sub>
