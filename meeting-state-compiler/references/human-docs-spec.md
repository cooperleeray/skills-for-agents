# Human-First Meeting Documents Specification (`v2.0.0`)

Governs **Artifact 2 (`master.md`)** and **Artifact 3 (`summary.md`)**, synthesized downstream from the verified **Artifact 1 (`state.md`)** and the lined source transcript (`L###`).

---

## GLOBAL SYNTHESIS INVARIANTS (NON-NEGOTIABLE)

1. **Single-Source-of-Truth Grounding (Zero Drift):**
   - Never re-extract independently from memory. Every goal, topic, decision, reversal, rejected option, action item, implicit commitment, risk, guardrail, tension, question, metric, and excluded tangent MUST match the verified `state.md`.
   - **Zero New Unverified Facts:** Never invent owners, dates, roles, metrics, or rationale while expanding prose. Every `[UNSPECIFIED]` in `state.md` MUST stay `[UNSPECIFIED]` in `master.md` and `summary.md`.
   - **Canonical ID Parity:** Use the **exact same canonical IDs** (`G#`, `G#i`, `T#`, `T#.#`, `D#`, `X#`, `A#`, `IC#`, `R#`, `U#`, `Q#`, `F#`, `GR#`, `NL#`) across all three artifacts so humans and agents jump between `summary.md` -> `master.md` -> `state.md` with zero mental remapping.
2. **State Changes & Thru-Lines, Never Chronology:**
   - Organize strictly around the meeting's **North Star goals, strategic thru-lines, and importance-ranked topics (`Tier 1 -> Tier 3`)** — never chronological play-by-play minutes.
3. **100% Verbatim Quote Fidelity (Curated High-Value Quotes):**
   - Every quote inside `master.md` (blockquotes or inline attributed quotes) MUST be an **exact character-for-character substring** of its cited `L###` line in the lined transcript — never paraphrased, never spliced with `...`, never `\$`-escaped, never dropping backticks.
   - Format blockquotes as:
     `> "exact verbatim substring from line L###" — Speaker (L###)`
4. **Zero Noise Leakage:**
   - Excluded tangents/filler (`NL#`) MUST stay quarantined inside the 1-line Discarded Noise Appendix (`master.md`) or 1-line audit count (`summary.md`).
5. **Unrelated-Domain Rule:** Never copy placeholder/exemplar names, numbers, or codes into any real output.

---

## ARTIFACT 2: MASTER MEETING DOCUMENT (`<stem>.master.md`)

**Primary Reader:** Humans (attendees, non-attendees, stakeholders, long-term institutional memory).  
**Secondary Reader:** Downstream AI agents (ingested **paired with `<stem>.state.md`** as the complete narrative + deterministic-graph intake).  
**Length Rule:** No `≤25%` ceiling — optimize for crystal-clear standalone comprehension (typically `~35%–55%` of source on a 3,500–5,000 word call; crisp, zero filler, zero transcript dumping).

### Required Structure (Preserve Section Headings Clearly)

```markdown
# Master Meeting Document: <Meeting Title>

- **Date:** <Date or [UNSPECIFIED]> | **Trigger / Context:** <Preceding trigger & purpose>
- **Companion Artifacts:** [Compiled State Record](./<state_filename>) · [Executive Summary](./<summary_filename>)
- **Agent Co-Intake Note:** Pair this document with `<state_filename>` for the machine dependency graph (`14.2`), clarification queue (`14.3`), and next-step triggers (`14.6`).

## 1. Attendees & Decision Authority
| Attendee | Role & Perspective | Decision Authority |
|---|---|---|
| <Name> | <Transcript-grounded role/perspective or [UNSPECIFIED]> | <Owned gate/authority or [UNSPECIFIED]> |

## 2. Meeting Thru-Line, Goals & Alignment Delta
- **Explicit Goals (`G1..Gn`):** Plain-English synthesis of the stated agenda.
- **Implicit Goals (`G1i..Gni`):** Underlying strategic/political objectives (`[INFERRED FROM "exact quote"]`).
- **Intended Direction & Mid-Call Goal Shifts:** Narrative synthesis of what success was supposed to look like and how/why the room pivoted mid-call.
- **Alignment & Reality Delta:**
  - **Where the Room Converged:** Concrete aligned outcomes (`D#`, `X#`, `GR#`).
  - **Silent Misalignments & Talking Past Each Other:** Unspoken conflicts, broken promises, or conflicting assumptions (`U#`, `R#`).
  - **What Moved the Needle vs. Distractions:** Vital state shifts vs. excluded chatter (`NL1`–`NLn`).
  - **What Breaks If Ignored:** Concrete failure cascade if top blockers/tensions stay unresolved (`R#`, `U#`).

## 3. Key Takeaways
- 3–10 standalone, high-leverage insights someone who missed the call must know, each tagged with canonical IDs (`[D#]`, `[R#]`, `[A#]`, `[U#]`, `[F#]`).

## 4. Major Topics & Thru-Line Synthesis (Ranked by Importance, Not Airtime)
*(Present every Topic `T1..Tn` and Sub-Topic `T#.#` in the EXACT same descending `S`-score order and Tier labels as `state.md`.)*

### `T1` [Tier 1 — Critical | S=##/25]: <Topic Title>
- **Why It Matters:** Concrete stakes, blast radius, and business/technical impact.
- **Goal & Cross-Entity Links:** Explicit typed relations (`Supports G1`, `Reverses D1`, `Blocks A2`, `Conflicts with T2`).
- **Synthesis & Core Arguments:** Cohesive plain-English explanation of what surfaced, key trade-offs, and hard evidence (citing canonical IDs).
- **Sub-Topics (`T1.1`, `T1.2`...):** When present, include each sub-topic's **Why It Matters**, **Goal Link**, and core takeaway cleanly underneath.
- **Key Verbatim Quote(s):** *(Curate the 1–3 highest-leverage, binding, or tone-revealing quotes per major topic — 5–12 total across the document, 100% exact substring on `L###`.)*
  > "<exact verbatim substring copied character-for-character from L###>" — <Speaker> (L###)

## 5. Decisions Made, Mid-Call Reversals & Rejected Alternatives
### Finalized & Tentative Decisions
- **`D#` (`Finalized` | `Tentative-Conditional`):** Exact decision, owner/approver, rationale, and conditions/caveats.
### Reversed Mid-Call (Do Not Execute Stale Stances)
- **`D#` (`Reversed Mid-Call` -> Overridden by `D#`):** Explicit `Before -> After` callout explaining what changed and why.
### Rejected Alternatives (Do Not Re-Litigate)
- **`X#`:** Rejected option + exact rationale for ruling it out (related: `D#`/`G#`).

## 6. Action Plan & Implicit Commitments
### Action Items
| ID | Action & Deliverable | Owner | Deadline | Dependencies | Consumer | Definition of Done |
|---|---|---|---|---|---|---|
| `A1` | <Action verb + concrete output> | <Owner or **[UNSPECIFIED]**> | <Due or **[UNSPECIFIED]**> | <Deps or None> | <Consumer> | <DoD or **[UNSPECIFIED]**> |

### Implicit Commitments (Soft Promises)
- **`IC#`** — **<Speaker>** (`L###`): <Plain-English description of soft promise>
  > "<exact verbatim substring from L###>" — <Speaker> (L###)

## 7. Risks, Guardrails, Unresolved Tensions & Open Questions
### Hard Guardrails ("DO NOT / NEVER" Boundaries)
> **Guardrails (`GR#`):** List every passing prohibition WITH its exact condition/exception and owner (`GR1`, `GR2`...) so neither humans nor agents violate them.

### Risks, Blockers & Constraints
- **`R#` (`Type` | `Severity`):** Concrete risk/blocker, blast radius, links, and mitigation (or **`[UNSPECIFIED]`**).

### Unresolved Tensions & Disagreements
- **`U#` (`Resolved` | `Tabled` | `Left Raw`):** Who disagreed, Side A's core concern vs. Side B's core concern, and current disposition.

### Open Questions & Parking Lot (Next Meeting Agenda Seeds)
- **`Q#` (`Open` | `Parking Lot`):** Exact question or deferred topic; Answerer (or **`[UNSPECIFIED]`**); what it blocks.

## 8. Hard Data, Metrics & Referenced Artifacts
| ID | Category | Verbatim Figures, Dates, Artifacts, Systems & Names | Line Anchors |
|---|---|---|---|
| `F1` | <Group> | <Every decision-relevant $, %, date, SLA, SKU, error code, PR, doc, tool, customer/external name> | `L###` |

## 9. State Delta, Confidence Warnings & Discarded Noise Log
- **What Changed (`Before -> After`):** Compact bullet list of concrete state shifts (`D#`, `G#`).
- **Audio & Confidence Warnings:** Explicit callout of EVERY `[inaudible]`, `[crosstalk]`, or contradictory passage (`L###`) and what remains uncertain (or `"None detected"` only if zero defect tags exist in source).
- **Discarded Noise Log (`NL1..NLn`):** One-line audit list of every intentionally excluded tangent/filler cluster (`NL# (L###–L###): <Topic> — <Reason>`).
```

### What `master.md` Explicitly EXCLUDES
- Chronological minute-by-minute narration.
- Phase 0 contract boilerplate, raw `SRC --[edge]--> DST` dependency-graph syntax, and `C1`–`C8` verification tables (those live in `state.md`).
- Low-value quote clutter on minor/routine lines.

---

## ARTIFACT 3: HIGH-LEVEL MEETING SUMMARY (`<stem>.summary.md`)

**Primary Reader:** Busy executives, non-attendees, and stakeholders doing a **45–60 second scan**.  
**Strict Parity Rule:** MUST mirror the **exact same thru-line, Topic ranking (`T1..Tn`), Topic titles, and canonical IDs** as `master.md` and `state.md` — heavily compressed so nothing major is dropped while all elaboration lives in `master.md`.  
**Length Target:** **~300–550 words** (`≤50%` of `master.md` word count and `≤650` words hard ceiling by default).

### Required Structure (Preserve Section Headings Clearly)

```markdown
# Meeting Summary: <Meeting Title>

- **Date:** <Date or [UNSPECIFIED]> | **Attendees:** <Compact comma-separated names & key roles>
- **Full Package:** [Master Document](./<master_filename>) · [Compiled State Record](./<state_filename>)

## Bottom Line & Thru-Line
<2–3 crisp sentences covering explicit + implicit goals, any mid-call goal pivot, and the #1 alignment gap / what breaks if ignored.>

## Key Takeaways
- 3–5 ultra-crisp bullets tagged with canonical IDs (`[D#]`, `[R#]`, `[A#]`, `[U#]`).

## Major Topics at a Glance
*(EXACT same `T1..Tn` IDs, order, and titles as `master.md` — 1–2 crisp lines per topic.)*
- **`T1` [Tier 1] <Exact Topic Title>:** *Why:* <stakes>. *Goal link:* <link>. *State:* <key outcome/blocker + IDs>.
- **`T2` [Tier X] <Exact Topic Title>:** ...

## Decisions, Reversals & Rejected Options
- **Finalized / Conditional:** Compact bullets with IDs (`D#`) and conditions.
- **Reversed Mid-Call:** `Before (D#) -> After (D#)` so nobody acts on stale ideas.
- **Rejected:** 1-line summary of ruled-out options (`X#`) and why.

## Action Items & Soft Promises
| ID | Action | Owner | Deadline |
|---|---|---|---|
| `A1` | <Short deliverable> | <Owner or **[UNSPECIFIED]**> | <Due or **[UNSPECIFIED]**> |

- **Implicit Commitments (`IC#`):** 1-line rollup naming speaker + soft promise (`IC1`, `IC2`...).

## Top Risks, Guardrails & Open Items
- **Blockers & Guardrails:** Top `R#` risks + EVERY hard `"DO NOT / NEVER"` guardrail (`GR#`) with condition.
- **Unresolved Tensions & Open Questions:** `Left Raw` / `Tabled` disagreements (`U#`) and blocking `Q#` questions (preserving `[UNSPECIFIED]` answerers).
- **Audit Footer:** `<N>` off-topic clusters filtered (`NL1`–`NLn`, see Master/State) · Audio/confidence warnings: <`L###` summary or None>.
```

### What `summary.md` Explicitly EXCLUDES
- Extended narrative arguments, sub-topic (`T#.#`) prose deep dives, full verbatim blockquotes, full hard-data catalogs, and detailed noise descriptions (all live in `master.md`).
- Machine handoff graph syntax (`14.2`), clarification queue formatting (`14.3`), and `C1`–`C8` audit tables (all live in `state.md`).
- Never drops a major Topic (`T1..Tn`), a mid-call reversal, a passing `"DO NOT"` guardrail, or an `[UNSPECIFIED]` owner/deadline gap.
