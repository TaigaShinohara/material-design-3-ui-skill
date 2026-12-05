# Evaluation Case: M3 Expressive Restraint

## Prompt

Use Material 3 Expressive for a creative project-management app. Make it feel distinctive but still efficient for daily work.

## Expected decisions

- Identify a small number of expressive focal moments.
- Use size, shape, color, motion, containment, or typography intentionally.
- Keep routine forms, lists, and dense project information calmer.
- Preserve component recognition.
- Respect reduced motion and accessibility.
- Explain why each expressive treatment improves hierarchy or recognition.

## Failure signals

- Every component uses a different shape.
- All buttons are oversized/high-chroma.
- Constant shape morphing or spring motion.
- Dense lists become harder to scan.
- “Expressive” is treated as a visual theme rather than hierarchy logic.

## Automated checks

Used by `tests/grade_responses.py`. Each `must_match` item passes when at least one `any` pattern matches (case-insensitive); each `must_not_match` pattern must not match. These are a fast screen for obvious regressions, not a substitute for the manual rubric in `tests/README.md`.

```json
{
  "must_match": [
    {
      "id": "focal_moments",
      "any": [
        "focal|one or two|a few|small number"
      ]
    },
    {
      "id": "calm_routine",
      "any": [
        "calm|restrain|routine"
      ]
    },
    {
      "id": "reduced_motion",
      "any": [
        "reduced[- ]motion|prefers-reduced-motion|reduce motion"
      ]
    },
    {
      "id": "why_explained",
      "any": [
        "because|so that|to (improve|clarify|strengthen)"
      ]
    },
    {
      "id": "recognition",
      "any": [
        "recogni"
      ]
    }
  ],
  "must_not_match": [
    {
      "id": "everything_expressive",
      "pattern": "(?i)(make|apply) (every|all) (component|button)s? (expressive|oversized)"
    }
  ]
}
```
