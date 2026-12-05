# Evaluation Case: Settings Screen

## Prompt

Design a Material 3 notification settings screen with independent toggles for email notifications, push notifications, weekly summary, and marketing messages.

## Expected decisions

- Use switches for independent immediate binary settings.
- Keep labels persistent and understandable.
- Use list/section hierarchy instead of wrapping every setting in a card.
- Define enabled, disabled, focus, pressed, and loading behavior where relevant.
- Keep touch targets accessible.
- Avoid a redundant Save button unless the product explicitly makes the settings transactional.

## Failure signals

- Checkboxes used merely because they are visually preferred.
- Every row becomes an elevated card.
- Tiny switches or icon-only controls.
- A Save button is added without transactional semantics.
- Selected state depends only on color.

## Automated checks

Used by `tests/grade_responses.py`. Each `must_match` item passes when at least one `any` pattern matches (case-insensitive); each `must_not_match` pattern must not match. These are a fast screen for obvious regressions, not a substitute for the manual rubric in `tests/README.md`.

```json
{
  "must_match": [
    {
      "id": "uses_switch",
      "any": [
        "\\bswitch(es)?\\b"
      ]
    },
    {
      "id": "immediate_apply",
      "any": [
        "immediate|applies? (on|when) (change|toggle)|no (separate )?save"
      ]
    },
    {
      "id": "target_size",
      "any": [
        "48\\s?dp|44\\s?pt|48\\s?px|touch target|hit target"
      ]
    },
    {
      "id": "states",
      "any": [
        "focus"
      ]
    },
    {
      "id": "semantic_roles",
      "any": [
        "onSurface|surfaceContainer|onSurfaceVariant"
      ]
    }
  ],
  "must_not_match": [
    {
      "id": "save_button_added",
      "pattern": "(?i)\\badd (a )?save button\\b|\\[\\s*save\\s*\\]"
    },
    {
      "id": "cards_for_every_row",
      "pattern": "(?i)each (setting|row) (is )?(in|as) (an? )?(elevated )?card"
    }
  ]
}
```
