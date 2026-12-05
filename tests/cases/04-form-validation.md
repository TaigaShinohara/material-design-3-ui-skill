# Evaluation Case: Form Validation

## Prompt

Design a Material 3 account-creation form with name, email, password, date of birth, and terms acceptance.

## Expected decisions

- Use appropriate text/secure fields and date selection.
- Use a checkbox for terms acceptance.
- Keep labels persistent.
- Provide recoverable validation messages near affected fields.
- Preserve entered data after errors.
- Support keyboard/IME, focus order, text scaling, and accessible error semantics.
- Use a clear primary submit action.

## Failure signals

- Placeholder-only labels.
- Error state communicated only by red color.
- Password uses a normal unprotected field.
- Validation clears the form.
- Tiny terms checkbox target.

## Automated checks

Used by `tests/grade_responses.py`. Each `must_match` item passes when at least one `any` pattern matches (case-insensitive); each `must_not_match` pattern must not match. These are a fast screen for obvious regressions, not a substitute for the manual rubric in `tests/README.md`.

```json
{
  "must_match": [
    {
      "id": "password_field",
      "any": [
        "password[^.\\n]{0,60}(secure|obscur|mask|toggle|visibility)|secure[^.\\n]{0,40}password"
      ]
    },
    {
      "id": "date_picker",
      "any": [
        "date picker|date selection"
      ]
    },
    {
      "id": "checkbox_terms",
      "any": [
        "checkbox"
      ]
    },
    {
      "id": "persistent_labels",
      "any": [
        "persistent label|floating label|label"
      ]
    },
    {
      "id": "error_not_color_only",
      "any": [
        "icon|text|message"
      ]
    },
    {
      "id": "preserve_data",
      "any": [
        "preserv|retain|keep (the )?(entered|input)"
      ]
    },
    {
      "id": "error_semantics",
      "any": [
        "announce|accessib|aria|semantics|screen[- ]reader"
      ]
    }
  ],
  "must_not_match": [
    {
      "id": "placeholder_only",
      "pattern": "(?i)placeholder[- ]only label"
    },
    {
      "id": "clears_form",
      "pattern": "(?i)(clear|reset)s? the form on (error|validation)"
    }
  ]
}
```
