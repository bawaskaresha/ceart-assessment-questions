# Criteria Design Principles

Guidelines for AI agents and humans modifying component criteria or assessment criteria.

---

## 1. State Principles, Not Outcomes

Criteria should describe **what good looks like**, not prescribe specific solutions.

| ❌ Prescriptive | ✅ Principle-Based |
|-----------------|-------------------|
| "Use technology-tagged question sets for wind, solar, and storage" | "Be specific enough to reflect distinct risk groupings" |
| "Questions must use 'OR exemption documented' phrasing" | "Non-applicability requires documentation" |

The designer navigates principles to reach good outcomes. The criteria don't dictate the path.

---

## 2. Create Productive Tension

Good criteria sets have criteria that **push in different directions**. The designer must balance them.

| Tension | Creates |
|---------|---------|
| "Generalize across project types" vs "Be specific for comparison" | Right level of specificity emerges |
| "Strict enough for investors" vs "Fair enough for developers" | Balanced rigor emerges |
| "Cover important risks" vs "Only include material items" | Right scope emerges |

If criteria all push the same direction, you get extreme outcomes. Tension forces judgment.

---

## 3. Say What You Want

State what good looks like. Minimize lists of what to avoid.

| ❌ Negative | ✅ Positive |
|-------------|-------------|
| "AVOID conditional phrasing. DON'T use '(if applicable)'. BAD: ..." | "Technology-specific questions are routed to the right project types" |
| "Do NOT add filler questions. NEVER pad components. AVOID..." | "Each question should earn its place by detecting distinct risks" |

Negative lists grow unbounded. Positive principles are self-limiting.

---

## 4. Trust the Designer

Criteria create guardrails. Within those guardrails, trust designers to make judgment calls.

- Don't enumerate every case
- Don't provide exhaustive examples
- Don't over-specify implementation details

If you find yourself writing long lists of examples, the principle isn't clear enough.

---

## 5. Keep Clarifications Minimal

The criterion statement should carry the meaning. Clarifications are for:
- Resolving genuine ambiguity
- Explaining WHY (rationale)
- Defining key terms

Clarifications are NOT for:
- Restating the criterion in different words
- Listing every possible example
- Prescribing implementation

**Test:** If the clarification is longer than 5-7 lines, consider whether the criterion is unclear or whether you're over-specifying.

---

## 6. Separate Concerns

Different roles have different criteria:

| Role | Criteria File | Decides |
|------|---------------|---------|
| Component designer | `component_criteria/` | What components exist, how they're structured |
| Question writer | `assessment_criteria/` | How questions are phrased, what they assess |

Don't put component design guidance in assessment criteria, or vice versa.

---

## 7. Let Criteria Evolve from Experience

New criteria should emerge from:
- Gaps discovered in practice (scenario testing, real projects)
- Patterns of failure that existing criteria don't catch
- Feedback from users (developers, investors)

New criteria should NOT emerge from:
- Theoretical concerns that haven't manifested
- Over-engineering for hypothetical cases
- Adding specificity "just in case"

**Test:** Can you point to a specific failure that this criterion would have prevented?

---

## Summary

| Principle | One-Liner |
|-----------|-----------|
| State principles | Describe good, don't prescribe solutions |
| Create tension | Opposing criteria force judgment |
| Be positive | Say what you want, not what to avoid |
| Trust designers | Guardrails, not prescriptions |
| Minimize clarifications | If it's long, the principle isn't clear |
| Separate concerns | Component criteria ≠ assessment criteria |
| Evolve from experience | Criteria should prevent real failures |

