# ISO/IEC 27001:2022 gap and risk kit

> **Practice work.** Kestrelpay is a fictional company. Every finding, name and number here is invented.

**Kestrelpay** is a 120-person payments company in Mumbai. It runs on AWS, builds its own software and uses an outside support team. It wants ISO 27001 certification in 2027.

## The answer in one minute

- **Not ready for a stage 1 audit yet.** There is no internal audit, and there was no Statement of Applicability until this review.
- **59 of 92 applicable controls are in place.** 26 are partial and 7 are missing.
- **16 gaps are high priority.** Fix admin access, slow patching, real data in test systems and leaver access first.
- **11 of 12 risks are High or Critical today.** The plan brings that down to 0.

## Control status by theme

| Theme | Implemented | Partial | Missing | Not applicable |
| :-- | :-- | :-- | :-- | :-- |
| Organisational | 16 | 16 | 5 | 0 |
| People | 7 | 1 | 0 | 0 |
| Physical | 12 | 2 | 0 | 0 |
| Technological | 24 | 7 | 2 | 1 |

## What's inside

| File | Use it to |
| :-- | :-- |
| [Gap assessment](gap-assessment.md) | See what is missing, who owns it and what to do |
| [Risk register](risk-register.md) | See each risk today and after treatment |
| [Risk treatment plan](risk-treatment-plan.md) | Track the actions by due date |
| [Statement of Applicability](statement-of-applicability.md) | Check all 93 Annex A controls |
| [Excel workbook](iso-27001-kit.xlsx) | Edit it: scores, ratings and totals update by themselves |

## How I scored it

- **Status:** *Implemented* means evidence was seen. *Partial* means it exists but has a gap. *Missing* means no evidence.
- **Risk score:** likelihood (1 to 5) × impact (1 to 5). Critical is 16 or more, High is 10 to 15, Medium is 5 to 9, Low is under 5.
- **Control names** are my own short labels. Use the standard itself for the official wording.
