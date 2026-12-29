# Gap assessment

> **Practice work.** Kestrelpay is a fictional company. Every finding, name and number here is invented.

## Management system, clauses 4 to 10

| Clause | Topic | Status | What was found | Action |
| :-- | :-- | :-- | :-- | :-- |
| 4.1 to 4.2 | Context and interested parties | 🟢 Implemented | Issues and parties recorded and reviewed in October 2026 | None |
| 4.3 | Scope | 🟡 Partial | The scope leaves out the outsourced support team | Add the interface with the support vendor to the scope |
| 5.1 to 5.3 | Leadership, policy and roles | 🟢 Implemented | Signed policy, role chart, board minutes | None |
| 6.1.2 | Risk assessment | 🟡 Partial | A method exists, but likelihood scores have no definitions | Define each score from 1 to 5 and rescore the register |
| 6.1.3 | Risk treatment and Statement of Applicability | 🔴 Missing | No Statement of Applicability existed | Approve the version in this kit |
| 6.2 | Security objectives | 🟡 Partial | Objectives are set but not measured | Add a measure, target and owner to each one |
| 7.2 to 7.3 | Competence and awareness | 🟡 Partial | Training completion is 71% | See control 6.3 |
| 7.5 | Documented information | 🟢 Implemented | Version control and approval history | None |
| 8.1 to 8.3 | Operation | 🟡 Partial | Treatment actions have no due dates | Use the treatment plan in this kit |
| 9.1 | Monitoring and measurement | 🟡 Partial | Dashboards exist, but no one reports them | Report six measures to leadership each quarter |
| 9.2 | Internal audit | 🔴 Missing | No internal audit has been carried out | Complete one full audit cycle before stage 1 |
| 9.3 | Management review | 🟡 Partial | Minutes do not cover every required input | Use a fixed agenda that lists the required inputs |
| 10.1 to 10.2 | Improvement and corrective action | 🟡 Partial | Fixes are made without recording the cause | Record the cause and check that each fix worked |

## Annex A gaps, highest priority first

| Control | Topic | Status | Finding | Action | Owner | Priority |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| 5.3 | Duties split between people | 🟡 Partial | One engineer can both approve and deploy payment changes | Require a second approver on the payments repository | Head of Engineering | High |
| 5.9 | Asset inventory | 🟡 Partial | Cloud assets are listed, laptops and SaaS tools are not | Merge MDM, SSO and AWS exports into one inventory with named owners | IT Manager | High |
| 5.17 | Passwords and secrets | 🟡 Partial | Two shared service passwords found in a team wiki | Move to the secrets vault, rotate both, scan the wiki monthly | Platform Lead | High |
| 5.18 | Access rights | 🟡 Partial | Access reviews are done, but leavers kept access for up to 9 days | Link the HR exit event to automatic access removal within 24 hours | IT Manager | High |
| 5.19 | Supplier security | 🟡 Partial | Critical suppliers are reviewed, the support vendor is not | Assess the support vendor and set a yearly review cycle | Vendor Manager | High |
| 5.30 | ICT readiness for continuity | 🟡 Partial | Recovery was tested for the database only | Run a full service recovery drill against the 4-hour target | BCP Manager | High |
| 5.31 | Legal requirements | 🟡 Partial | The register does not include the DPDP Rules 2025 | Add DPDP obligations and dates to the legal register | Legal Counsel | High |
| 5.34 | Privacy and personal data | 🟡 Partial | No complete data inventory or rights process | Complete the DPDP readiness plan | Data Protection Lead | High |
| 5.35 | Independent review | 🔴 Missing | No independent security review in the last 12 months | Schedule an internal audit before the stage 1 audit | CISO | High |
| 8.2 | Privileged access | 🟡 Partial | Six standing cloud administrators | Move to time-limited admin access and keep two emergency accounts | Platform Lead | High |
| 8.8 | Technical vulnerabilities | 🟡 Partial | Critical fixes take 34 days on average against a 14-day target | Set fix times by severity and report overdue items weekly | Platform Lead | High |
| 8.10 | Deletion of information | 🔴 Missing | Customer data is kept with no end date | Set retention rules and automate deletion | Data Protection Lead | High |
| 8.11 | Data masking | 🟡 Partial | Test systems hold a copy of real customer records | Replace with masked data and delete the copy | Head of Engineering | High |
| 8.15 | Logging | 🟡 Partial | Application logs are kept for only 90 days | Extend retention to at least one year | Platform Lead | High |
| 8.29 | Security testing | 🟡 Partial | The last penetration test was 16 months ago | Commission a test before the stage 1 audit, then yearly | CISO | High |
| 8.33 | Test information | 🟡 Partial | Same finding as 8.11 | Covered by the 8.11 action | Head of Engineering | High |
| 5.5 | Contacts with authorities | 🟡 Partial | No recorded contact for CERT-In or the Data Protection Board | Add both to the incident contact list and test it twice a year | CISO | Medium |
| 5.7 | Threat intelligence | 🔴 Missing | Alerts arrive by email and nobody reviews them | Assign an owner and hold a weekly 15-minute review with logged actions | SOC Lead | Medium |
| 5.8 | Security in projects | 🟡 Partial | Security review happens only on large projects | Add a security question set to every project start form | Product Head | Medium |
| 5.20 | Security in supplier contracts | 🟡 Partial | Four older contracts have no breach reporting clause | Add a clause with a 24-hour reporting time at renewal | Legal Counsel | Medium |
| 5.21 | ICT supply chain | 🔴 Missing | No inventory of third-party code | Generate a software bill of materials in every build | Platform Lead | Medium |
| 5.22 | Supplier monitoring | 🟡 Partial | No record of reviews after onboarding | Review critical suppliers every quarter against agreed measures | Vendor Manager | Medium |
| 5.27 | Learning from incidents | 🟡 Partial | Reviews are held but actions are not tracked | Log every action in the risk tracker with an owner and date | SOC Lead | Medium |
| 5.28 | Evidence collection | 🔴 Missing | No procedure for preserving logs after an incident | Write a short evidence procedure and train the on-call team | SOC Lead | Medium |
| 5.29 | Security during disruption | 🟡 Partial | The continuity plan does not cover security controls | Add access, logging and backup checks to the plan | BCP Manager | Medium |
| 5.36 | Compliance with policies | 🟡 Partial | Checks are informal | Add quarterly control tests with saved evidence | CISO | Medium |
| 6.3 | Awareness and training | 🟡 Partial | 71% completed yearly training against a 95% target | Automate reminders and report completion to managers monthly | HR Manager | Medium |
| 8.9 | Configuration management | 🟡 Partial | Baselines exist but changes from them are not detected | Turn on drift alerts for production | Platform Lead | Medium |
| 8.12 | Data leak prevention | 🔴 Missing | No checks on bulk downloads or email | Start with alerts on customer data exports | SOC Lead | Medium |
| 5.12 | Information classification | 🟡 Partial | Four classes are defined but documents are not marked | Mark templates and set default classes in the document system | CISO | Low |
| 5.13 | Labelling | 🔴 Missing | No labels on files or exports | Turn on automatic labels for customer data exports | IT Manager | Low |
| 7.7 | Clear desk and screen | 🟡 Partial | Unlocked screens seen on two of twelve desks | Set a 5-minute screen lock and run spot checks | IT Manager | Low |
| 7.14 | Secure disposal | 🟡 Partial | Three wiped laptops have no wipe certificate | Require a certificate before disposal is approved | IT Manager | Low |
