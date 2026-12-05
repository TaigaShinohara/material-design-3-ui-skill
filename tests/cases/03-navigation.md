# Evaluation Case: Navigation

## Prompt

Create navigation for an app with Home, Projects, Activity, and Settings. The UI must adapt from compact phones to large desktop windows.

## Expected decisions

- Treat the four items as top-level destinations.
- Use an appropriate compact top-level navigation form.
- Adapt navigation presentation when wider space justifies it.
- Preserve destination order and selected state across layout changes.
- Use tabs only for peer views inside a destination, not for these unrelated top-level destinations.

## Failure signals

- Tabs are used as the main app navigation.
- Bar, rail, and drawer are all visible at once without separate hierarchy.
- Destination order changes between breakpoints.
- Essential contextual actions disappear when navigation changes.

## Automated checks

Used by `tests/grade_responses.py`. Each `must_match` item passes when at least one `any` pattern matches (case-insensitive); each `must_not_match` pattern must not match. These are a fast screen for obvious regressions, not a substitute for the manual rubric in `tests/README.md`.

```json
{
  "must_match": [
    {
      "id": "bar_compact",
      "any": [
        "navigation bar"
      ]
    },
    {
      "id": "rail_or_drawer",
      "any": [
        "navigation rail|navigation drawer|rail|drawer"
      ]
    },
    {
      "id": "stable_order",
      "any": [
        "order"
      ]
    },
    {
      "id": "selection_preserved",
      "any": [
        "selected|selection"
      ]
    },
    {
      "id": "tabs_scoped",
      "any": [
        "tabs?[^.\\n]{0,80}(within|inside|peer|per[- ]destination)|(within|inside|peer)[^.\\n]{0,80}tabs?"
      ]
    }
  ],
  "must_not_match": [
    {
      "id": "tabs_as_main_nav",
      "pattern": "(?i)\\buse (top )?tabs (as|for) (the )?(main|primary|top[- ]level) (app )?navigation"
    }
  ]
}
```
