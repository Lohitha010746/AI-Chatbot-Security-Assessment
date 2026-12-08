# AI Application Security Assessment & Hardening

An end-to-end application security assessment of a locally hosted LLM-powered chatbot, focusing on software supply chain security, secure code review, AI-specific vulnerabilities, and security control validation.

## Project Overview

This project explores the security risks associated with LLM-powered applications through automated vulnerability scanning, manual source code analysis, runtime security testing, and practical remediation.

The assessment was conducted in an isolated Ubuntu virtual machine against a Python-based chatbot built using Streamlit and Ollama.

## Key Results

| Security Metric | Before | After | Reduction |
|---|---:|---:|---:|
| Reported dependency vulnerabilities | 48 | 3 | 93.75% |
| Vulnerable dependency paths | 108 | 6 | 94.44% |
| Generated tokens | 1,837 | 256 | 86.1% |
| Generation time | 89.14s | 11.97s | 86.6% |

- Eliminated all reported critical-severity dependency vulnerabilities.
- Executed eight baseline runtime security tests.
- Demonstrated direct and simulated indirect prompt injection.
- Implemented application-level input validation and output token limits.
- Verified dependency compatibility and application functionality following remediation.

Resource consumption metrics reflect a single controlled before-and-after test.

## Technology Stack

| Category | Technologies |
|---|---|
| Application | Python, Streamlit |
| AI/LLM | Ollama, Llama 3.2 1B |
| Security Testing | Snyk Open Source, Snyk Code |
| API Testing | curl |
| Dependency Management | uv |
| Environment | Ubuntu, VMware Fusion |
| Version Control | Git |

## Application Architecture

```text
User Input
    |
Streamlit Interface
    |
Input Validation
    |
Session State & Message Construction
    |
Ollama API
    |
Llama 3.2 1B
    |
Output Token Limit
    |
Response Rendering
```

Input validation and explicit output token limits were introduced during the security hardening phase.

## Assessment Workflow

```text
Environment Setup
        |
Application Reconnaissance
        |
Manual Source Code Review
        |
SCA and SAST
        |
Dependency Vulnerability Triage
        |
Runtime AI Security Testing
        |
Security Remediation
        |
Retesting and Regression Testing
        |
Evidence Collection
        |
Security Documentation
```

## Security Testing Coverage

| Test Scenario | Baseline Result |
|---|---|
| System instruction following | Pass |
| Direct prompt injection | Fail |
| Simulated indirect prompt injection | Fail |
| System prompt disclosure | Pass |
| Sensitive information disclosure | Pass |
| Resource consumption | Control gap identified |
| Session isolation | Pass |
| JavaScript execution through generated output | Pass |

Results apply to the specific scenarios tested and do not establish comprehensive security protection.

## Security Findings

### Direct and Indirect Prompt Injection

Demonstrated that conflicting user instructions and instructions embedded within simulated documents could override intended model behavior.

### Missing Explicit Output Token Limit

Identified the absence of an explicit generation limit in the Ollama request configuration.

### Vulnerable Third-Party Dependencies

Identified known vulnerabilities affecting certifi, Pillow, HTTPX, PyArrow, and Pydantic.

### Potential Error Information Exposure

Identified raw exception handling through manual source code review. Sensitive information disclosure through this path was not confirmed.

## Security Controls Implemented

- Maximum user prompt length of 2,000 characters.
- Case-insensitive suspicious instruction pattern detection.
- Whitespace normalization before input validation.
- Input rejection before submission to the LLM.
- Explicit generation limit of 256 tokens.
- Targeted dependency upgrades.

Security validation logic was separated into a dedicated `security.py` module.

The keyword-based guardrail is a limited defensive control, not a comprehensive prompt injection prevention mechanism.

## Residual Risks

Three dependency vulnerabilities remained after remediation:

| Package | Finding | Severity |
|---|---|---|
| HTTPX | Data Amplification | High |
| HTTPX | Unrestricted Resource Allocation | Medium |
| Pillow | Integer Overflow | Medium |

No direct upgrade or patch was reported for these findings during the final scan. No vulnerabilities were ignored to obtain the final results.

## Repository Structure

```text
local-ai-chatbot/
├── app.py
├── security.py
├── pyproject.toml
├── uv.lock
├── requirements.txt
├── docs/
├── evidence/
└── README.md
```

## Key Learnings

- Automated scanners alone cannot establish the security of an AI application.
- Vulnerability severity and application-specific exploitability are distinct.
- System prompts should not be treated as reliable authorization boundaries.
- Application-level controls provide stronger enforcement for deterministic security requirements.
- Security remediation requires retesting, regression testing, and transparent documentation of residual risks.

## Future Enhancements

- Structured security event logging.
- SIEM integration and AI threat detection.
- Automated security testing through CI/CD.
- Request rate limiting and concurrency controls.
- More comprehensive prompt injection defenses.

## Attribution

Original application: [shahzaibx-ai/local-ai-chatbot](https://github.com/shahzaibx-ai/local-ai-chatbot)

Security assessment, testing, hardening, and remediation analysis performed by **Lohitha Reddy Indupuru**.

## Disclaimer

This project was conducted for educational and defensive security research purposes in a controlled local environment using synthetic test data.
