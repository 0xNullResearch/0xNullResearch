![0xNull — Information Security Specialist](assets/banner.svg)

<p align="center">
  <a href="#engineering-evidence">Engineering evidence</a> ·
  <a href="#selected-work">Selected work</a> ·
  <a href="#capabilities">Capabilities</a> ·
  <a href="#operating-principles">Operating principles</a>
</p>

## Engineering evidence

![Verified engineering metrics, public commit activity, and defensive workflow](assets/dashboard.svg)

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

Reproducible AppSec tooling for explicitly authorized review. The first module audits HTTP security headers and cookie attributes without executing response content.

[![Tests: 13 passed](https://img.shields.io/badge/Tests-13_passed-1267ed)](https://github.com/0xNullResearch/security-lab/blob/main/tests/test_http_headers_audit.py)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-050e20?logo=python&logoColor=7fb3ff)](https://www.python.org/)
[![Runtime: stdlib](https://img.shields.io/badge/Runtime-stdlib_only-050e20)](https://github.com/0xNullResearch/security-lab/blob/main/tools/http_headers_audit.py)

| Artifact | What it demonstrates | Verification |
| :--- | :--- | :--- |
| [HTTP header audit](https://github.com/0xNullResearch/security-lab/blob/main/tools/http_headers_audit.py) | URL validation, DNS/IP policy, redirect revalidation, TLS verification, bounded responses, header and cookie analysis | **13 unit tests** plus a real HTTP smoke test |
| [Offline test suite](https://github.com/0xNullResearch/security-lab/blob/main/tests/test_http_headers_audit.py) | Deterministic coverage through a local threading HTTP server; no external target required | Ruff lint and format checks passing |
| [Lab report template](https://github.com/0xNullResearch/security-lab/blob/main/docs/lab-report-template.md) | Scope, evidence, remediation, and retest documentation | Markdown review |
| [Mobile research baseline](https://github.com/0xNullResearch/security-lab/blob/main/mobile/README.md) | Isolated Android research environment and data-handling checklist | Manual, version-dependent |

**Quick start**

```bash
git clone https://github.com/0xNullResearch/security-lab.git
cd security-lab
python3 tools/http_headers_audit.py https://example.com --json
```

## Capabilities

| Security engineering | Defensive operations | Research focus |
| :--- | :--- | :--- |
| Python 3.11+ · stdlib tooling | KUMA · KATA · KES · KESL | OWASP Top 10 · HTTP controls |
| Pytest · Ruff · JSON reporting | Security-event investigation | Authentication and authorization review |
| PowerShell · C# · MySQL | Active Directory · GPO · VMs | Static and dynamic analysis in isolated labs |
| Safe defaults · failure thresholds | Remediation support · documentation | Networking · cryptography · MITRE ATT&CK |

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
