# Implementation Examples

Use this reference when the task asks for actual code, or to sanity-check that a handoff maps cleanly to implementation. The snippets are **illustrative patterns, not copy-paste production code**: confirm API names and stability against current official release notes before shipping (see "Source of truth" in `SKILL.md`).

## Jetpack Compose (`androidx.compose.material3`)

Theme once, consume roles everywhere:

```kotlin
MaterialTheme(
    colorScheme = colorScheme,   // from dynamic color or a generated brand scheme
    typography = typography,
    shapes = shapes,
) { AppContent() }
```

Components read roles, never literals:

```kotlin
Text(
    text = title,
    style = MaterialTheme.typography.titleMedium,
    color = MaterialTheme.colorScheme.onSurface,
)

Surface(color = MaterialTheme.colorScheme.surfaceContainer) { /* grouped content */ }
```

Immediate setting: a switch applies on change and has no Save button.

```kotlin
ListItem(
    headlineContent = { Text("Notifications") },
    trailingContent = { Switch(checked = enabled, onCheckedChange = onToggle) },
    modifier = Modifier.toggleable(
        value = enabled, role = Role.Switch, onValueChange = onToggle,
    ),
)
```

Recoverable field error: message next to the field, not colour alone.

```kotlin
OutlinedTextField(
    value = email, onValueChange = onEmail,
    label = { Text("Email") },
    isError = error != null,
    supportingText = { error?.let { Text(it) } },   // e.g. "Enter an address like name@example.com"
)
```

Transient feedback with one relevant action:

```kotlin
scope.launch {
    val result = snackbarHostState.showSnackbar(
        message = "Message archived", actionLabel = "Undo",
        duration = SnackbarDuration.Short,
    )
    if (result == SnackbarResult.ActionPerformed) onUndo()
}
```

Notes:

- Icon-only controls need `contentDescription`; `IconButton` already provides a 48dp touch target.
- Adaptive navigation and panes come from the Material 3 adaptive libraries; check their current stability before depending on them.
- Expressive APIs (`MotionScheme.expressive()` and related) may be experimental; gate them behind an explicit decision.

## Web (CSS custom properties)

Expose roles as tokens (names follow the `--md-sys-*` convention used by Material Web) and build states from overlays:

```css
:root {
  --md-sys-color-primary: #6750a4;      /* generated from the project's token pipeline */
  --md-sys-color-on-primary: #ffffff;
  --md-sys-color-surface-container: #f3edf7;
  --md-sys-color-on-surface: #1d1b20;
}

.btn-filled {
  position: relative;
  min-block-size: 48px; min-inline-size: 48px;
  padding-inline: 24px;
  color: var(--md-sys-color-on-primary);
  background: var(--md-sys-color-primary);
  border: 0; border-radius: 20px;
}
.btn-filled::before {            /* state layer */
  content: ""; position: absolute; inset: 0; border-radius: inherit;
  background: currentColor; opacity: 0; pointer-events: none;
}
.btn-filled:hover::before { opacity: .08; }
.btn-filled:is(:focus-visible, :active)::before { opacity: .12; }
.btn-filled:focus-visible { outline: 3px solid var(--md-sys-color-primary); outline-offset: 2px; }

@media (prefers-reduced-motion: reduce) {
  * { transition-duration: 0.01ms !important; animation-duration: 0.01ms !important; }
}
```

Notes:

- The literals above live only in the token layer; components consume the variables.
- Use logical properties (`padding-inline`, `inset-inline-start`) so RTL works.
- Prefer native elements (`<button>`, `<input type="checkbox" role="switch">`, `<dialog>`) over custom divs.

## SwiftUI

See `references/expressiveui-swiftui.md`. There is no official Material library; rebuild the role/geometry/motion rather than tinting stock controls, and keep native accessibility by using style protocols.
