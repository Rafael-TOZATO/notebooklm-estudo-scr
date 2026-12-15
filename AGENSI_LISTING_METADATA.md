# Agensi Listing — SCR Financial Intelligence

Prepared against the Agensi publication specification. Texts are ready to copy into the listing fields.

## Step 1 — Skill package

ZIP filename: `scr-financial-intelligence-skill.zip`  
Required entry point: `SKILL.md`

## Step 2 — Listing details

### Skill Name
SCR Financial Intelligence

### Summary
Analyze Brazilian Central Bank SCR reports, organize credit operations and commitments, compare reporting periods, identify items for verification, and generate clear, evidence-based financial governance summaries from files you provide.

### What it does
- Extracts credit operations, balances, statuses, limits, guarantees, and reference dates from SCR reports.
- Separates debts, credit limits, co-obligations, and credit to be released.
- Compares available reporting periods and highlights changes without inventing missing data.
- Explains SCR terminology, reporting cycles, and correction procedures using Banco Central references.
- Produces structured summaries, reconciliation tables, and administrative checklists while protecting personal identifiers.

### Who it's for

**1. Individuals reviewing their own SCR report**  
Deliverable: organized summary of operations, balances, status, reference dates, and items to verify.  
Try: "Analyze my attached SCR report and explain each category in plain Portuguese."

**2. Financial organization and credit-support professionals**  
Deliverable: evidence-based document review and a categorized view of reported commitments.  
Try: "Separate debt balances, limits, co-obligations, and credit to be released in this report."

**3. Administrative and compliance teams**  
Deliverable: traceable extraction, period comparison, and a checklist of discrepancies requiring institutional confirmation.  
Try: "Compare these two SCR reports and list only the changes supported by the documents."

**4. Financial educators and consultants**  
Deliverable: plain-language explanations of SCR fields and a neutral report for educational discussions.  
Try: "Explain what the SCR records mean and distinguish reported facts from points that need confirmation."

### Full Description

# Understand your SCR report with structured, evidence-based analysis

SCR Financial Intelligence turns a user-provided Brazilian Central Bank SCR report into a clear, organized analysis. It helps you understand what is shown in the document, separate different types of credit commitments, compare available reference months, and identify information that deserves confirmation with the responsible institution.

## What you can do

- **Read and organize** report information such as institutions, operations, balances, statuses, reference dates, limits, co-obligations, and credit to be released.
- **Separate categories** so credit limits and guarantees are not incorrectly added to debt balances.
- **Compare periods** to identify new records, amount changes, status changes, and historical entries.
- **Understand terminology** using official Banco Central do Brasil references.
- **Prepare next steps** with a neutral checklist for contacting the institution responsible for a disputed or unrecognized record.

## How it works

1. Upload the SCR report or a legible excerpt.
2. The skill identifies the document's issue date and data-base month.
3. It extracts only information visible in the source and organizes the records.
4. It calculates totals only when the categories and reference dates are comparable.
5. It produces an executive summary, tables, points to verify, limitations, and sources.

## Important limitations

This is a document-analysis skill. It does not access Registrato, Gov.br, Banco Central, bank accounts, or credit bureau systems. It cannot obtain a report for you, change or delete a record, settle a debt, negotiate with a bank, or predict credit approval. A record in SCR is not, by itself, a credit score or an automatic prohibition on obtaining credit. Corrections must be handled by the institution responsible for the information, following Banco Central's official procedures.

For privacy, redact CPF, account numbers, addresses, authentication codes, and other unnecessary personal identifiers before uploading documents. Never share passwords or one-time codes.

## Built for traceability

The analysis distinguishes facts extracted from the report, calculations derived from those facts, and points that require confirmation. Missing or unreadable information is explicitly identified rather than guessed.

### Technical details
Character target: under 1,500 characters.

### Technical details — paste into Agensi
Universal SKILL.md package. No API key, paid integration, or external account is required to analyze user-provided files. The skill reads supplied PDFs, text, spreadsheets, and legible images when supported by the host agent. It includes an analysis framework, privacy checklist, output structure, and official Banco Central reference links. It does not connect to Registrato, Gov.br, banks, or credit bureaus and does not modify financial records.

## Step 3 — See it in action

### The request

"Analyze the two SCR reports I attached. Identify the issue date and data-base month of each one, organize the credit operations by institution and status, keep debt balances separate from limits, co-obligations, and credit to be released, compare the periods, and prepare a concise report with calculations, items I should verify, and administrative next steps. Mask my personal identifiers."

### The result

# SCR Report Review — Illustrative output structure

**Scope:** document-based analysis of the two files supplied by the user.  
**Status:** illustrative format only; no real report values are represented below.

## 1. Executive summary

The review identifies the reference period of each document, extracts the operations visible in the reports, and separates debt balances from other commitments. Any difference between periods is described only when both reports provide comparable fields. No credit score or approval prediction is produced.

## 2. Document identification

| Field | Report A | Report B |
|---|---|---|
| Issue date | Extract from file | Extract from file |
| Data-base month | Extract from file | Extract from file |
| Completeness | Confirm pages | Confirm pages |
| Personal identifiers | Masked | Masked |

## 3. Extracted operations

| Institution | Operation | Data-base | Reported amount | Status | Category |
|---|---|---|---:|---|---|
| As displayed in source | As displayed in source | YYYY-MM | Not reproduced in this example | As displayed | Debt / limit / guarantee / credit to release |

## 4. Reconciliation rules

Debt balances are totaled separately for each data-base month. Credit limits, co-obligations, and credit to be released remain in their own categories. If a field is missing or unreadable, it is marked "Not identified in the document". No estimated value is inserted.

## 5. Period comparison

The comparison lists new, changed, unchanged, and absent records only when the operation and reference periods can be matched. A historical overdue entry is not treated as proof that the current balance remains overdue.

## 6. Items to verify

- Records the report holder does not recognize.
- Differences between documents that cannot be reconciled from the visible fields.
- Missing pages, unreadable amounts, or absent data-base labels.
- Status or balance questions that require confirmation by the institution responsible.

## 7. Administrative next steps

Contact the institution responsible for the reported operation through its official service channel and retain the protocol. If unresolved, use its ombudsman channel. If the matter remains unresolved, consult Banco Central's official complaint route. The skill does not promise correction or removal.

## 8. Limitations and sources

This result is based on the documents provided, not on a live connection to Registrato or Banco Central. Official references are listed in the package under `references/official-sources.md`. The report should identify the pages and rows supporting each extracted value.

## Step 4 — Compatibility

### Compatibility Note
Compatible with agents that support the open SKILL.md standard, including Claude Code, Codex CLI, Cursor, VS Code Copilot, Gemini CLI, and other compatible agents. Actual file-reading capabilities depend on the host agent. No API key or external financial-account connection is required.

## Step 5 — Pricing, tags, categories, and permissions

### Suggested pricing
One-time purchase. Suggested initial test price: US$ 5.00. Validate conversion and support demand before changing the price.

### Tags
`scr`, `registrato`, `banco-central`, `relatorio-de-credito`, `analise-financeira`, `governanca-financeira`, `credit-report`, `financial-analysis`, `brazil`, `document-analysis`

### Categories
1. Finanças e Contabilidade
2. Pesquisa e Análise
3. Dados e Bancos de Dados

### Permissions

**Requires**
- No external account or API key.

**Optional**
- File-reading capability in the host agent.
- Browser/network access only when checking current official Banco Central pages.

**Note for buyers**
Nothing to install: the skill runs in a compatible AI agent and analyzes files you provide. Do not upload credentials or unnecessary personal identifiers.

**Tools Used**
- Read Files
- Browser (optional, for current official reference checks)

**Needs access to**
- No connected financial service.

**File Scopes**
- `**/*.pdf`
- `**/*.txt`
- `**/*.md`
- `**/*.csv`
- `**/*.xlsx`
- `**/*.png`
- `**/*.jpg`
- `**/*.jpeg`

### FAQ

**Does it access my Registrato account?**  
No. It only analyzes reports and excerpts that you provide. Never share your Gov.br credentials.

**Does it change or remove SCR records?**  
No. It can help organize questions and administrative next steps. The institution responsible for the record handles corrections through the official process.

**Does an SCR record automatically prevent new credit?**  
No. The existence of a record in SCR is not, by itself, an automatic prohibition on obtaining credit. Each institution makes its own credit decision.

**Does it calculate a credit score?**  
No. It extracts and explains report information but does not create a credit score or predict approval.

**What files can I provide?**  
PDFs, text, spreadsheets, and legible images, subject to the file-reading capabilities of the agent you use.

**Does it require an API key?**  
No. No external API is required for the document-analysis workflow.
