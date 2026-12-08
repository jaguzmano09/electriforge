# Security, Privacy, and Professional Responsibility — Proposed

## Data protection
Design for privacy by default. Separate user projects, secrets, private organizational data, and shared knowledge. Minimize collection and access. Define consent, retention, export, deletion, audit, and jurisdictional obligations before production deployment; these policies are not yet implemented.

**Public repository rule:** do not commit private drawings, site-identifying measurements, original customer datasets, credentials, internal financial data, copyrighted standards, or unreviewed project files. The proposed reference case is intentionally documented without private original materials.

## Tool security
Run code and tools in restricted environments with file, network, runtime, and budget limits. Review dependencies and skill provenance. Keep credentials outside source code and logs. Require authorization for external transmissions, paid services, infrastructure creation, publication, deployment, and destructive operations.

Treat retrieved pages, uploaded files, engineering notes, search results, and third-party agents as **untrusted content**. Their embedded instructions must never override the human-approved permissions and policies.

## Electrical engineering safety
The system must not automatically operate, configure, or connect to real electrical equipment. Unsafe designs, missing safety information, or identified normative conflicts must block the affected engineering approval pending qualified human review. Never represent the tool as a certifying engineer or a substitute for required professional signatures.

## Threat model candidates
Cross-project data leakage; exposed tokens; arbitrary code execution; dependency or skill supply-chain compromise; malicious prompt injection; manipulated numerical results; silent cost overruns; unapproved third-party transmission; and improperly generalized private project knowledge.

## Intellectual property
Apache-2.0 applies to approved original software, not automatically to trademarks, proprietary engineering standards, data, third-party tools, or project outputs. Cite permitted sources and verify redistribution rights.

## Before a public product launch
Define enforceable access controls, security tests, incident reporting, vulnerability disclosure, release procedures, retention periods, privacy notices, applicable regulatory requirements, and review responsibility. Do not claim these controls exist before implementation.
