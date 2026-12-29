# Statement of Applicability

> **Practice work.** Kestrelpay is a fictional company. Every finding, name and number here is invented.

59 implemented, 26 partial, 7 missing, 1 not applicable.

## Organisational controls (37)

| Control | Topic | Applies | Status | Reason, evidence or gap |
| :-- | :-- | :-- | :-- | :-- |
| 5.1 | Security policy set | Yes | 🟢 Implemented | Policy set v2.1, approved by the CEO, reviewed yearly |
| 5.2 | Security roles assigned | Yes | 🟢 Implemented | RACI chart, CISO appointment letter |
| 5.3 | Duties split between people | Yes | 🟡 Partial | One engineer can both approve and deploy payment changes |
| 5.4 | Management backs the policy | Yes | 🟢 Implemented | Quarterly security review minutes |
| 5.5 | Contacts with authorities | Yes | 🟡 Partial | No recorded contact for CERT-In or the Data Protection Board |
| 5.6 | Contacts with expert groups | Yes | 🟢 Implemented | Membership of an industry security forum |
| 5.7 | Threat intelligence | Yes | 🔴 Missing | Alerts arrive by email and nobody reviews them |
| 5.8 | Security in projects | Yes | 🟡 Partial | Security review happens only on large projects |
| 5.9 | Asset inventory | Yes | 🟡 Partial | Cloud assets are listed, laptops and SaaS tools are not |
| 5.10 | Acceptable use | Yes | 🟢 Implemented | Acceptable use policy, signed on joining |
| 5.11 | Return of assets | Yes | 🟢 Implemented | Exit checklist, last five leavers sampled |
| 5.12 | Information classification | Yes | 🟡 Partial | Four classes are defined but documents are not marked |
| 5.13 | Labelling | Yes | 🔴 Missing | No labels on files or exports |
| 5.14 | Information transfer | Yes | 🟢 Implemented | Transfer policy, TLS enforced, secure file link tool |
| 5.15 | Access control rules | Yes | 🟢 Implemented | Access control policy, role matrix |
| 5.16 | Identity management | Yes | 🟢 Implemented | Single sign-on, unique IDs, no shared accounts in sample |
| 5.17 | Passwords and secrets | Yes | 🟡 Partial | Two shared service passwords found in a team wiki |
| 5.18 | Access rights | Yes | 🟡 Partial | Access reviews are done, but leavers kept access for up to 9 days |
| 5.19 | Supplier security | Yes | 🟡 Partial | Critical suppliers are reviewed, the support vendor is not |
| 5.20 | Security in supplier contracts | Yes | 🟡 Partial | Four older contracts have no breach reporting clause |
| 5.21 | ICT supply chain | Yes | 🔴 Missing | No inventory of third-party code |
| 5.22 | Supplier monitoring | Yes | 🟡 Partial | No record of reviews after onboarding |
| 5.23 | Cloud service security | Yes | 🟢 Implemented | Cloud baseline, shared responsibility matrix |
| 5.24 | Incident planning | Yes | 🟢 Implemented | Incident response plan v1.4 |
| 5.25 | Event assessment | Yes | 🟢 Implemented | Severity matrix, ten tickets sampled |
| 5.26 | Incident response | Yes | 🟢 Implemented | Two incident records traced from alert to closure |
| 5.27 | Learning from incidents | Yes | 🟡 Partial | Reviews are held but actions are not tracked |
| 5.28 | Evidence collection | Yes | 🔴 Missing | No procedure for preserving logs after an incident |
| 5.29 | Security during disruption | Yes | 🟡 Partial | The continuity plan does not cover security controls |
| 5.30 | ICT readiness for continuity | Yes | 🟡 Partial | Recovery was tested for the database only |
| 5.31 | Legal requirements | Yes | 🟡 Partial | The register does not include the DPDP Rules 2025 |
| 5.32 | Intellectual property | Yes | 🟢 Implemented | Licence register, open-source policy |
| 5.33 | Protection of records | Yes | 🟢 Implemented | Retention schedule, write-once storage for audit logs |
| 5.34 | Privacy and personal data | Yes | 🟡 Partial | No complete data inventory or rights process |
| 5.35 | Independent review | Yes | 🔴 Missing | No independent security review in the last 12 months |
| 5.36 | Compliance with policies | Yes | 🟡 Partial | Checks are informal |
| 5.37 | Written procedures | Yes | 🟢 Implemented | Runbooks for backup, deployment and recovery |

## People controls (8)

| Control | Topic | Applies | Status | Reason, evidence or gap |
| :-- | :-- | :-- | :-- | :-- |
| 6.1 | Screening | Yes | 🟢 Implemented | Background check records, eight joiners sampled |
| 6.2 | Employment terms | Yes | 🟢 Implemented | Security clauses in contracts |
| 6.3 | Awareness and training | Yes | 🟡 Partial | 71% completed yearly training against a 95% target |
| 6.4 | Disciplinary process | Yes | 🟢 Implemented | HR policy section 9 |
| 6.5 | Duties after leaving | Yes | 🟢 Implemented | Exit letter with confidentiality reminder |
| 6.6 | Confidentiality agreements | Yes | 🟢 Implemented | Signed agreements, ten sampled |
| 6.7 | Remote working | Yes | 🟢 Implemented | Remote work policy, device encryption report |
| 6.8 | Event reporting | Yes | 🟢 Implemented | Report button and chat channel, tested |

## Physical controls (14)

| Control | Topic | Applies | Status | Reason, evidence or gap |
| :-- | :-- | :-- | :-- | :-- |
| 7.1 | Physical perimeter | Yes | 🟢 Implemented | Office floor plan, access-controlled doors |
| 7.2 | Physical entry | Yes | 🟢 Implemented | Badge logs, visitor register |
| 7.3 | Securing offices | Yes | 🟢 Implemented | Locked server and records rooms |
| 7.4 | Physical monitoring | Yes | 🟢 Implemented | CCTV with 30-day retention |
| 7.5 | Environmental threats | Yes | 🟢 Implemented | Fire detection test certificate |
| 7.6 | Working in secure areas | Yes | 🟢 Implemented | Escort rule for visitors |
| 7.7 | Clear desk and screen | Yes | 🟡 Partial | Unlocked screens seen on two of twelve desks |
| 7.8 | Equipment placement | Yes | 🟢 Implemented | Site walk-through |
| 7.9 | Assets off site | Yes | 🟢 Implemented | Encrypted laptops, tracking enabled |
| 7.10 | Storage media | Yes | 🟢 Implemented | USB storage blocked by policy |
| 7.11 | Supporting utilities | Yes | 🟢 Implemented | UPS service record |
| 7.12 | Cabling security | Yes | 🟢 Implemented | Locked network cabinet |
| 7.13 | Equipment maintenance | Yes | 🟢 Implemented | Maintenance contract and log |
| 7.14 | Secure disposal | Yes | 🟡 Partial | Three wiped laptops have no wipe certificate |

## Technological controls (34)

| Control | Topic | Applies | Status | Reason, evidence or gap |
| :-- | :-- | :-- | :-- | :-- |
| 8.1 | User devices | Yes | 🟢 Implemented | Device management, 98% compliant |
| 8.2 | Privileged access | Yes | 🟡 Partial | Six standing cloud administrators |
| 8.3 | Limiting information access | Yes | 🟢 Implemented | Role-based access, tested on five roles |
| 8.4 | Source code access | Yes | 🟢 Implemented | Repository permissions reviewed |
| 8.5 | Secure sign-in | Yes | 🟢 Implemented | Multi-factor sign-in enforced through SSO |
| 8.6 | Capacity | Yes | 🟢 Implemented | Autoscaling, capacity dashboard |
| 8.7 | Malware protection | Yes | 🟢 Implemented | Endpoint protection on all laptops |
| 8.8 | Technical vulnerabilities | Yes | 🟡 Partial | Critical fixes take 34 days on average against a 14-day target |
| 8.9 | Configuration management | Yes | 🟡 Partial | Baselines exist but changes from them are not detected |
| 8.10 | Deletion of information | Yes | 🔴 Missing | Customer data is kept with no end date |
| 8.11 | Data masking | Yes | 🟡 Partial | Test systems hold a copy of real customer records |
| 8.12 | Data leak prevention | Yes | 🔴 Missing | No checks on bulk downloads or email |
| 8.13 | Backup | Yes | 🟢 Implemented | Daily backups, restore test record |
| 8.14 | Redundancy | Yes | 🟢 Implemented | Two availability zones |
| 8.15 | Logging | Yes | 🟡 Partial | Application logs are kept for only 90 days |
| 8.16 | Monitoring | Yes | 🟢 Implemented | Alerts reviewed around the clock |
| 8.17 | Clock sync | Yes | 🟢 Implemented | Managed time service |
| 8.18 | Privileged utilities | Yes | 🟢 Implemented | Restricted and logged |
| 8.19 | Software installation | Yes | 🟢 Implemented | Approved software list |
| 8.20 | Network security | Yes | 🟢 Implemented | Firewall rule review, June 2026 |
| 8.21 | Network service security | Yes | 🟢 Implemented | Provider agreements reviewed |
| 8.22 | Network separation | Yes | 🟢 Implemented | Separate production and corporate networks |
| 8.23 | Web filtering | Yes | 🟢 Implemented | DNS filtering on all devices |
| 8.24 | Cryptography | Yes | 🟢 Implemented | Encryption standard, managed keys |
| 8.25 | Secure development lifecycle | Yes | 🟢 Implemented | Development policy, review gates |
| 8.26 | Application security needs | Yes | 🟢 Implemented | Security requirements template |
| 8.27 | Secure design | Yes | 🟢 Implemented | Design principles, threat model for payments |
| 8.28 | Secure coding | Yes | 🟢 Implemented | Static analysis in the build |
| 8.29 | Security testing | Yes | 🟡 Partial | The last penetration test was 16 months ago |
| 8.30 | Outsourced development | No | ⚪ Not applicable | All software is built in-house |
| 8.31 | Separate environments | Yes | 🟢 Implemented | Separate cloud accounts |
| 8.32 | Change management | Yes | 🟢 Implemented | Ten changes traced to approval |
| 8.33 | Test information | Yes | 🟡 Partial | Same finding as 8.11 |
| 8.34 | Protection during audit testing | Yes | 🟢 Implemented | Read-only auditor accounts |

Controls apply because they treat a risk in the [register](risk-register.md), meet a legal or contract duty, or are basic good practice for the scope.
