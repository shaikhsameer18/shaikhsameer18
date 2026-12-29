# Risk register

> **Practice work.** Kestrelpay is a fictional company. Every finding, name and number here is invented.

| Rating | Today | After treatment |
| :-- | :-- | :-- |
| 🔴 Critical | 2 | 0 |
| 🟠 High | 9 | 0 |
| 🟡 Medium | 1 | 6 |
| 🟢 Low | 0 | 6 |

| ID | Risk | Controls | With no controls | Today | After treatment | Owner |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| R01 | A stolen admin account exposes the payment platform | 8.2, 5.17 | 🔴 20 Critical | 🟠 15 High | 🟡 5 Medium | Platform Lead |
| R02 | A known flaw is exploited before it is fixed | 8.8, 8.29 | 🔴 20 Critical | 🔴 16 Critical | 🟡 8 Medium | Platform Lead |
| R03 | Real customer data leaks from a test system | 8.11, 8.33 | 🔴 20 Critical | 🟠 15 High | 🟢 3 Low | Head of Engineering |
| R04 | A breach at the support vendor exposes customer data | 5.19, 5.20 | 🔴 16 Critical | 🔴 16 Critical | 🟡 6 Medium | Vendor Manager |
| R05 | A leaver keeps access and misuses it | 5.18 | 🟠 12 High | 🟠 12 High | 🟢 4 Low | IT Manager |
| R06 | A breach is reported late to the authorities | 5.5, 5.31, 5.34 | 🟠 15 High | 🟠 15 High | 🟢 4 Low | Data Protection Lead |
| R07 | Service cannot be restored within 4 hours | 5.30, 5.29 | 🟠 15 High | 🟠 10 High | 🟢 4 Low | BCP Manager |
| R08 | Customer data is kept longer than allowed | 8.10, 5.34 | 🟠 12 High | 🟠 12 High | 🟢 4 Low | Data Protection Lead |
| R09 | A developer pushes a harmful change to payments | 5.3 | 🟠 15 High | 🟠 10 High | 🟡 5 Medium | Head of Engineering |
| R10 | Staff fall for a phishing email | 6.3 | 🟠 15 High | 🟠 12 High | 🟡 6 Medium | HR Manager |
| R11 | An attack cannot be investigated because logs are gone | 8.15, 5.28 | 🔴 16 Critical | 🟠 12 High | 🟢 3 Low | SOC Lead |
| R12 | A cloud region outage stops payments | 8.14 | 🟠 10 High | 🟡 5 Medium | 🟡 5 Medium | CEO |
