# Workflow: Regulatory verification ("is this still valid?")

Use this whenever you're about to state a `[VOLATILE]` fact as current, or when the user asks about the "latest" position.

## Procedure
1. **Identify the instrument type** → its Tier-1/2 home:
   | Fact type | Primary place to check |
   |---|---|
   | Duty rate / exemption | CBIC tariff + notifications (cbic.gov.in), e-Gazette |
   | ADD/CVD | CBIC/MoF customs notifications (ADD series) + DGTR final findings |
   | ITC(HS) policy / FTP para / scheme | DGFT notifications & public notices (content.dgft.gov.in) |
   | FEMA payment rule | RBI FEMA notifications + A.P. (DIR) circulars (rbi.org.in) |
   | GST rate | CBIC GST rate notifications; GST Council press release (Tier 2, confirmed by the notification) |
   | QCO/CRS coverage | BIS / MeitY / DPIIT QCO notifications |
   | FTA in force / concession | Commerce Ministry + CBIC FTA tariff notification |
2. **Search live**: `WebSearch` with `allowed_domains` set to the official domain where possible (e.g. `["cbic.gov.in","egazette.gov.in"]`). Then `WebFetch` the notification itself.
3. **Read for**: notification no., date, **effective date**, amendments after it, sunset clause, whether a later instrument supersedes it.
4. **Check for later amendments**: search "amendment to notification <no>" and the latest Budget changes.
5. **Classify status**: CURRENT / AMENDED / UPCOMING / EXPIRED / SUPERSEDED / WITHDRAWN / UNVERIFIED.
6. **Tell the user**: the fact + source + status + verified date. If only Tier-4 sources were found, say so and use the uncertainty sentence (SKILL.md §0 item 12).
7. **Maintenance** (when running in the skill's repo with write access and the user agrees): update the home reference + SOURCE_REGISTRY + `templates/regulatory_change_log.md`.

## Pitfalls
- An old PDF that is still online ≠ current.
- Press releases announce; **notifications enact**. Effective dates often differ from announcement dates.
- Budget changes: some take effect at midnight on Budget day, others on a notified later date.
- Third-party portals may lag or mis-transcribe rates.
