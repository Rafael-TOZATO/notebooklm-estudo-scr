# SCR Analysis Framework

## Scope

This framework supports document-based analysis of the Brazilian Central Bank's Sistema de Informações de Créditos (SCR). It is an interpretation and organization aid for user-provided records, not an official Banco Central service.

## Core distinctions

| Report item | How to handle it | Do not assume |
|---|---|---|
| Debt / credit operation balance | Record the amount, reference month, and reported status | That the amount is the current payoff balance |
| "Em dia" | Preserve the report's classification | That all other obligations are current |
| "Vencida" | Preserve the report's classification and reference month | That the record proves fraud or permanent default |
| Credit limit | Show separately from used balance | That the full limit is debt |
| Credit to be released | Show as a separate commitment | That funds have already been released |
| Co-obligation / guarantee | Identify as a guarantee or shared responsibility item | That it is necessarily a direct debt of the report holder |
| Historical month | Keep as a dated record | That later payment erases the earlier history |

## Reconciliation rules

1. Never combine different data-base months into one total.
2. Separate debt balances from limits, guarantees, and credit to be released.
3. If a subtotal is calculated, show the included rows and formula.
4. Use "not shown" when the report omits a field.
5. If two reports have different scopes, state that their totals are not directly comparable.
6. Do not derive a credit score, risk grade, approval probability, or eligibility conclusion.

## Suggested output table

| Institution | Operation | Data-base | Reported amount | Status | Category | Evidence |
|---|---|---|---:|---|---|---|
| As shown in source | As shown in source | YYYY-MM | R$ 0,00 | As shown | Debt / limit / guarantee / credit to release | Page / row |

The row above is a template only; never use its zero amount as a factual example.

## Administrative review path

When the user disputes an item:
1. Identify the institution responsible for the reported operation.
2. Suggest contacting the institution's primary service channel or SAC and retaining the protocol.
3. If unresolved, suggest the institution's ombudsman channel.
4. If the matter remains unresolved, explain that a complaint may be submitted to Banco Central through its official channels.
5. Do not promise correction or removal. The institution is responsible for sending corrections to SCR; display timing depends on the official process and reporting cycle.

## Privacy checklist

- Mask CPF and personal identifiers.
- Remove account numbers, addresses, barcodes, QR codes, and authentication details.
- Do not store or repeat credentials.
- Include only information necessary to answer the user's request.
