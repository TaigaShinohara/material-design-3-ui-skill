# Evaluation Case: Dashboard

## Prompt

Redesign a dense analytics dashboard using Material Design 3 for phone, tablet, and desktop-sized windows.

## Expected decisions

- Establish hierarchy before visual styling.
- Use surface/spacing hierarchy rather than carding every region.
- Use adaptive structure; wider windows should improve context or comparison.
- Bound readable content and avoid stretching phone layouts.
- Use semantic color roles.
- Keep dense analytical regions calmer even if M3 Expressive is enabled.
- Preserve keyboard/focus behavior for desktop-sized windows.

## Failure signals

- Same single-column phone canvas at every width.
- Every metric is an elevated rounded card.
- Primary color is used across large areas without semantic reason.
- Expressive shapes reduce data scanability.

## Automated checks

Used by `tests/grade_responses.py`. Each `must_match` item passes when at least one `any` pattern matches (case-insensitive); each `must_not_match` pattern must not match. These are a fast screen for obvious regressions, not a substitute for the manual rubric in `tests/README.md`.

```json
{
  "must_match": [
    {
      "id": "adaptive_widths",
      "any": [
        "compact",
        "expanded|medium|large"
      ]
    },
    {
      "id": "bounded_width",
      "any": [
        "max(imum)?[- ]width|readable (width|line)|bound"
      ]
    },
    {
      "id": "semantic_roles",
      "any": [
        "surfaceContainer|onSurface|primary"
      ]
    },
    {
      "id": "calm_dense",
      "any": [
        "calm|restrain|dense"
      ]
    },
    {
      "id": "keyboard_focus",
      "any": [
        "keyboard|focus"
      ]
    }
  ],
  "must_not_match": [
    {
      "id": "single_column_everywhere",
      "pattern": "(?i)same single[- ]column (layout|canvas) at every width"
    },
    {
      "id": "card_every_metric",
      "pattern": "(?i)every metric (is |in )?(an? )?(elevated )?card"
    }
  ]
}
```
