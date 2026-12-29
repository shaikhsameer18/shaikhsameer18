# Personal data breach runbook

> **Practice work.** Kestrelpay is a fictional company. Every finding, name and number here is invented.

**The clock starts when anyone at Kestrelpay becomes aware of the breach.** Write down that time first.

```mermaid
flowchart LR
  A[Breach noticed] --> B[Contain it and save the logs]
  B --> C{Personal data affected?}
  C -- No --> D[Record it and close]
  C -- Yes --> E[Tell the Board without delay]
  E --> F[Tell affected people without delay]
  F --> G[Full report to the Board within 72 hours]
  G --> H[Fix the cause and review]
```

| When | Do this | Who |
| :-- | :-- | :-- |
| **Hour 0** | Log the time. Contain the breach. Save logs before changing anything | SOC Lead |
| **Within 1 hour** | Call the Data Protection Lead, CISO and Legal Counsel | SOC Lead |
| **Within 6 hours** | Report to CERT-In if it is a reportable cyber incident | CISO |
| **Without delay** | Tell the Board what happened, when, where, how much and the likely impact | Data Protection Lead |
| **Without delay** | Tell each affected person | Data Protection Lead |
| **Within 72 hours** | Send the Board the detailed report | Data Protection Lead |
| **Within 2 weeks** | Hold a review and log every action | CISO |

If 72 hours is not enough, ask the Board in writing for more time before the deadline.

## Message to affected people

> **Subject: Your Kestrelpay data was involved in a security incident**
>
> On [date and time], someone gained access to [system] without permission. This included your [exact data].
>
> **What this could mean for you:** [likely effect, in plain words]
>
> **What we have done:** [steps taken]
>
> **What you should do now:** [steps, such as changing your password]
>
> **Questions?** Contact [name] at [email] or [phone].
>
> We are sorry this happened.

## What the 72-hour report covers

- [ ] What happened and why
- [ ] What has been done, or will be done, to reduce harm
- [ ] What is known about who caused it
- [ ] Steps to stop it happening again
- [ ] A report on the messages sent to affected people
