# Risk treatment plan

> **Practice work.** Kestrelpay is a fictional company. Every finding, name and number here is invented.

| Due | Risk | Choice | Action | Owner | Score today | Target |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| 2027-01-20 | **R09** A developer pushes a harmful change to payments | Reduce | Second approver required on payment code | Head of Engineering | 10 | 5 |
| 2027-01-31 | **R03** Real customer data leaks from a test system | Avoid | Delete the copy and use masked data only | Head of Engineering | 15 | 3 |
| 2027-02-10 | **R05** A leaver keeps access and misuses it | Reduce | Automatic removal within 24 hours of exit | IT Manager | 12 | 4 |
| 2027-02-15 | **R01** A stolen admin account exposes the payment platform | Reduce | Time-limited admin access, vault for shared secrets | Platform Lead | 15 | 5 |
| 2027-02-20 | **R11** An attack cannot be investigated because logs are gone | Reduce | Keep logs for one year, write an evidence procedure | SOC Lead | 12 | 3 |
| 2027-02-28 | **R02** A known flaw is exploited before it is fixed | Reduce | Fix times by severity, yearly penetration test | Platform Lead | 16 | 8 |
| 2027-02-28 | **R06** A breach is reported late to the authorities | Reduce | Breach runbook, contact list, two drills a year | Data Protection Lead | 15 | 4 |
| 2027-03-01 | **R10** Staff fall for a phishing email | Reduce | Monthly reminders and quarterly phishing tests | HR Manager | 12 | 6 |
| 2027-03-15 | **R04** A breach at the support vendor exposes customer data | Reduce | Vendor assessment, contract clause, limited access | Vendor Manager | 16 | 6 |
| 2027-03-31 | **R07** Service cannot be restored within 4 hours | Reduce | Full recovery drill and updated continuity plan | BCP Manager | 10 | 4 |
| 2027-04-15 | **R08** Customer data is kept longer than allowed | Reduce | Retention rules with automatic deletion | Data Protection Lead | 12 | 4 |
| 2027-12-31 | **R12** A cloud region outage stops payments | Accept | Accepted by the CEO: two zones are in use and a second region costs more than the exposure. Review yearly | CEO | 5 | 5 |

**Sign-off:** risk owners approve the plan and accept the remaining risk before stage 1.
