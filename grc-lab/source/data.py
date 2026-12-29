"""One source of truth for both kits. Kestrelpay is fictional."""
import pathlib
HERE = pathlib.Path(__file__).parent
STATUS = {"I": "Implemented", "P": "Partial", "M": "Missing", "N": "Not applicable"}
THEMES = {"5": "Organisational", "6": "People", "7": "Physical", "8": "Technological"}
CONTROLS = []
for ln in (HERE / "controls.txt").read_text(encoding="utf-8").splitlines():
    f = ln.split("|")
    c = dict(id=f[0], name=f[1], status=STATUS[f[2]], note=f[3], theme=THEMES[f[0][0]])
    if f[2] in "PM":
        c.update(action=f[4], owner=f[5], priority=f[6])
    CONTROLS.append(c)
assert len(CONTROLS) == 93
assert [sum(c["theme"] == t for c in CONTROLS) for t in THEMES.values()] == [37, 8, 14, 34]

CLAUSES = [
 ("4.1 to 4.2", "Context and interested parties", "Implemented", "Issues and parties recorded and reviewed in October 2026", ""),
 ("4.3", "Scope", "Partial", "The scope leaves out the outsourced support team", "Add the interface with the support vendor to the scope"),
 ("5.1 to 5.3", "Leadership, policy and roles", "Implemented", "Signed policy, role chart, board minutes", ""),
 ("6.1.2", "Risk assessment", "Partial", "A method exists, but likelihood scores have no definitions", "Define each score from 1 to 5 and rescore the register"),
 ("6.1.3", "Risk treatment and Statement of Applicability", "Missing", "No Statement of Applicability existed", "Approve the version in this kit"),
 ("6.2", "Security objectives", "Partial", "Objectives are set but not measured", "Add a measure, target and owner to each one"),
 ("7.2 to 7.3", "Competence and awareness", "Partial", "Training completion is 71%", "See control 6.3"),
 ("7.5", "Documented information", "Implemented", "Version control and approval history", ""),
 ("8.1 to 8.3", "Operation", "Partial", "Treatment actions have no due dates", "Use the treatment plan in this kit"),
 ("9.1", "Monitoring and measurement", "Partial", "Dashboards exist, but no one reports them", "Report six measures to leadership each quarter"),
 ("9.2", "Internal audit", "Missing", "No internal audit has been carried out", "Complete one full audit cycle before stage 1"),
 ("9.3", "Management review", "Partial", "Minutes do not cover every required input", "Use a fixed agenda that lists the required inputs"),
 ("10.1 to 10.2", "Improvement and corrective action", "Partial", "Fixes are made without recording the cause", "Record the cause and check that each fix worked"),
]

# id, risk, controls, inherent (likelihood, impact), current, target, treatment, action, owner, due
RISKS = [
 ("R01", "A stolen admin account exposes the payment platform", "8.2, 5.17", (4,5), (3,5), (1,5), "Reduce", "Time-limited admin access, vault for shared secrets", "Platform Lead", "2027-02-15"),
 ("R02", "A known flaw is exploited before it is fixed", "8.8, 8.29", (5,4), (4,4), (2,4), "Reduce", "Fix times by severity, yearly penetration test", "Platform Lead", "2027-02-28"),
 ("R03", "Real customer data leaks from a test system", "8.11, 8.33", (4,5), (3,5), (1,3), "Avoid", "Delete the copy and use masked data only", "Head of Engineering", "2027-01-31"),
 ("R04", "A breach at the support vendor exposes customer data", "5.19, 5.20", (4,4), (4,4), (2,3), "Reduce", "Vendor assessment, contract clause, limited access", "Vendor Manager", "2027-03-15"),
 ("R05", "A leaver keeps access and misuses it", "5.18", (3,4), (3,4), (1,4), "Reduce", "Automatic removal within 24 hours of exit", "IT Manager", "2027-02-10"),
 ("R06", "A breach is reported late to the authorities", "5.5, 5.31, 5.34", (3,5), (3,5), (1,4), "Reduce", "Breach runbook, contact list, two drills a year", "Data Protection Lead", "2027-02-28"),
 ("R07", "Service cannot be restored within 4 hours", "5.30, 5.29", (3,5), (2,5), (1,4), "Reduce", "Full recovery drill and updated continuity plan", "BCP Manager", "2027-03-31"),
 ("R08", "Customer data is kept longer than allowed", "8.10, 5.34", (4,3), (4,3), (2,2), "Reduce", "Retention rules with automatic deletion", "Data Protection Lead", "2027-04-15"),
 ("R09", "A developer pushes a harmful change to payments", "5.3", (3,5), (2,5), (1,5), "Reduce", "Second approver required on payment code", "Head of Engineering", "2027-01-20"),
 ("R10", "Staff fall for a phishing email", "6.3", (5,3), (4,3), (3,2), "Reduce", "Monthly reminders and quarterly phishing tests", "HR Manager", "2027-03-01"),
 ("R11", "An attack cannot be investigated because logs are gone", "8.15, 5.28", (4,4), (4,3), (1,3), "Reduce", "Keep logs for one year, write an evidence procedure", "SOC Lead", "2027-02-20"),
 ("R12", "A cloud region outage stops payments", "8.14", (2,5), (1,5), (1,5), "Accept", "Accepted by the CEO: two zones are in use and a second region costs more than the exposure. Review yearly", "CEO", "2027-12-31"),
]

def rating(s):
    return "Critical" if s >= 16 else "High" if s >= 10 else "Medium" if s >= 5 else "Low"

INVENTORY = [
 ("Merchant sign-up", "Name, phone, email, business proof, PAN", "Consent", "Create and verify the merchant account", "AWS Mumbai", "Verification provider", "Life of account + 1 year", "High"),
 ("Payment processing", "Payer name, UPI ID or masked card, amount", "Consent, plus legal duty for records", "Process the payment and keep required records", "AWS Mumbai", "Bank, payment network", "As financial law requires", "High"),
 ("Customer support", "Name, phone, chat and call records", "Consent", "Answer questions and resolve complaints", "Support tool", "Support vendor", "1 year after closure", "Medium"),
 ("Marketing", "Name, email, preferences", "Separate consent", "Send product news", "Email tool", "Email provider", "Until withdrawal, then as the Rules require", "Medium"),
 ("Recruitment", "CV, contact details, interview notes", "Consent", "Assess job applicants", "HR system", "None", "1 year after decision", "Medium"),
 ("Employee records", "ID proof, bank details, attendance", "Employment purposes, s. 7(i)", "Pay and manage staff", "HR system", "Payroll provider", "As labour and tax law require", "High"),
 ("Website analytics", "Device ID, IP address, pages viewed", "Consent", "Improve the website", "Analytics tool", "Analytics provider", "At least 1 year for logs", "Low"),
]

DPDP = [
 ("Lawful basis", "s. 4, 6, 7", "", "Every activity has consent or another permitted use", "Partial", "Analytics runs before consent is given", "Block analytics until the visitor agrees", "Product Head", "2027-01-31", 50),
 ("Notice", "s. 5", "Rule 3", "Clear, standalone notice listing the data, the purpose and how to use rights", "Missing", "One long privacy policy covers everything", "Publish the notice in this kit at each collection point", "Legal Counsel", "2027-02-28", 50),
 ("Notice languages", "s. 5(3)", "Rule 3", "Notice available in English or any Eighth Schedule language", "Missing", "English only", "Translate, starting with Hindi and Marathi", "Legal Counsel", "2027-03-31", 50),
 ("Older consents", "s. 5(2)", "Rule 3", "Notice sent to people whose consent came before the Act applied", "Missing", "18,000 merchants have had no notice", "Send the new notice by email and in the app", "Data Protection Lead", "2027-04-30", 50),
 ("Withdrawing consent", "s. 6(4), 6(6)", "Rule 3", "As easy as giving consent, and processing stops", "Missing", "Users must email support", "Add a one-tap control in account settings", "Product Head", "2027-03-31", 50),
 ("Proof of consent", "s. 6(10)", "", "Able to prove that notice was given and consent obtained", "Partial", "Time is stored, the notice version is not", "Store the notice version with every consent", "Head of Engineering", "2027-02-28", 50),
 ("Processors", "s. 8(1), 8(2)", "Rule 6", "Valid contract and security terms with every processor", "Partial", "Two of six contracts have no data terms", "Sign data processing terms", "Legal Counsel", "2027-03-15", 50),
 ("Security safeguards", "s. 8(5)", "Rule 6", "Encryption or masking, access control, logging, backups", "Partial", "See ISO controls 8.2, 8.11 and 8.15", "Complete the ISO treatment plan", "CISO", "2027-02-28", 250),
 ("Breach reporting", "s. 8(6)", "Rule 7", "Tell the Board and affected people without delay, with full details to the Board in 72 hours", "Missing", "No process or contacts", "Adopt the runbook in this kit and run a drill", "Data Protection Lead", "2027-02-28", 200),
 ("Retention and logs", "s. 8(7)", "Rule 8", "Erase data when no longer needed, and keep required data and logs for at least one year", "Missing", "No end dates, and logs are kept for only 90 days", "Set retention rules and extend log storage", "Platform Lead", "2027-04-15", 50),
 ("Published contact", "s. 8(9)", "Rule 9", "Contact details for questions about personal data", "Missing", "Not published", "Publish on the website, in the app and in replies", "Data Protection Lead", "2027-01-31", 50),
 ("Rights requests", "s. 11 to 14", "Rule 14", "Access, correction, erasure, nomination and grievances", "Missing", "Handled case by case", "Adopt the rights process in this kit", "Data Protection Lead", "2027-03-31", 50),
 ("Children", "s. 9", "Rule 10", "Verifiable parental consent, no tracking or targeted ads", "Partial", "Terms require users to be 18, but nothing checks it", "Add an age declaration and review signs of misuse", "Product Head", "2027-03-31", 200),
 ("Transfers abroad", "s. 16", "Rule 15", "Follow any limits set by the government", "Partial", "Email provider location not recorded", "Record the location of every processor", "Vendor Manager", "2027-02-15", 50),
 ("Significant Data Fiduciary", "s. 10", "Rule 13", "Yearly impact assessment and audit, if named by the government", "Not applicable", "Not named as one at the time of review", "Check government notifications every quarter", "Legal Counsel", "Ongoing", 150),
]
