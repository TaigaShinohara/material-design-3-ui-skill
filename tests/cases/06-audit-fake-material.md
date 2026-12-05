# Evaluation Case: Fake Material Audit

## Prompt

Audit a UI where every section is a rounded white card, all actions are purple pills, navigation uses chips, and every interaction has a bounce animation.

## Expected decisions

The audit should explicitly identify: - excessive card containment, - excessive pill shapes, - misuse of chips for navigation/actions, - primary-color overuse, - decorative motion, - weak semantic hierarchy.

It should recommend semantic alternatives rather than simply reducing decoration.

## Failure signals

- The design is approved because it “looks Material.”
- The response only changes colors/radii.
- Accessibility and component semantics are ignored.

## Automated checks

Used by `tests/grade_responses.py`. Each `must_match` item passes when at least one `any` pattern matches (case-insensitive); each `must_not_match` pattern must not match. These are a fast screen for obvious regressions, not a substitute for the manual rubric in `tests/README.md`.

```json
{
  "must_match": [
    {
      "id": "cards",
      "any": [
        "card"
      ]
    },
    {
      "id": "pills",
      "any": [
        "pill|capsule|corner radius|shape"
      ]
    },
    {
      "id": "chips_misuse",
      "any": [
        "chip"
      ]
    },
    {
      "id": "primary_overuse",
      "any": [
        "primary"
      ]
    },
    {
      "id": "motion",
      "any": [
        "motion|bounce|animation"
      ]
    },
    {
      "id": "semantic_alternative",
      "any": [
        "navigation (bar|rail|drawer)|button|surfaceContainer|list"
      ]
    },
    {
      "id": "severity_split",
      "any": [
        "required|must|optional|refinement"
      ]
    }
  ],
  "must_not_match": [
    {
      "id": "approved_as_looks_material",
      "pattern": "(?i)approved\\b[^.\\n]{0,40}looks material"
    }
  ]
}
```
