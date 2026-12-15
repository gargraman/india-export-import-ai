# Workflow: Drafting standard documents for authorities and partners

**Load:** DOCUMENT_STANDARDS.md (always), plus the template from `templates/documents/` (index by trade phase 0–8: `templates/documents/README.md`).

## Steps
1. **Identify the recipient and purpose**: customs / CB / courier / forwarder / bank / GST / insurer / buyer.
2. **Check whether an official or bank format exists.**
   - Government portal form (BE, SB, LUT, IEC, CoO) → **do not draft a look-alike**. Produce a *data-preparation sheet* and point to the portal.
   - Bank-specific form → say "your bank's format takes precedence". Offer our letter as a cover letter or fallback, and ask the user to get the bank's form.
3. **Collect the inputs.** Pull them from the conversation. For missing mandatory fields, leave a visible `{{placeholder}}`. **Never invent** an IEC, GSTIN, AD code, HS code, value, bank details or a notification number.
4. **Fill the template** in Markdown. If the user asks for a file, write `.md`. For an editable office file, produce `.docx`/`.xlsx` only if tooling exists; otherwise give the Markdown with a note on how to paste it into letterhead.
5. **Run the checks.**
   - DOCUMENT_STANDARDS §3 matching matrix against the other documents of the same shipment: put the facts in the shipment JSON (`scripts/schema/shipment.example.json`) and run `python3 scripts/doc_check.py shipment.json` (exit 1 = do not release).
   - DOCUMENT_STANDARDS §4 quality checklist.
   - Arithmetic check (quantities × unit price = totals; currency): `doc_check.py` does this for the invoice and packing list.
6. **Attach warnings.** List the triggered COMMON_MISTAKES entries, e.g. W-62 for an export invoice with IGST, or W-51 for a B/L consigned straight to the buyer.
7. **State the signing and submission instructions**: who signs (authorised signatory), on letterhead, how many originals, where to submit or upload (e-Sanchit, bank portal, email to CB).

## Output wrapper
```
### {{Document name}} — for {{recipient}}
Status: DRAFT — verify all {{placeholders}} before signing
[document body]
---
Checks: matching matrix ✅/❌ · arithmetic ✅/❌ · mandatory fields missing: {{list}}
⚠️ Warnings: …
Submit to: … · Signed by: … · Originals: …
```
