# Material 3 Color System

Use this reference when defining, reviewing, or translating a UI color system.

## Principle

Color must communicate semantic role and hierarchy. Do not assign colors to components merely because they look attractive in isolation.

## Core role families

### Primary

- `primary` / `onPrimary`: highest-emphasis branded actions and content.
- `primaryContainer` / `onPrimaryContainer`: prominent contained emphasis with lower intensity.
- Do not apply `primary` to large amounts of body text or unrelated containers.

### Secondary

- `secondary` / `onSecondary`: supporting emphasis.
- `secondaryContainer` / `onSecondaryContainer`: supporting contained emphasis.

### Tertiary

- `tertiary` / `onTertiary`: contrasting accent when a third emphasis family is useful.
- `tertiaryContainer` / `onTertiaryContainer`: contained tertiary emphasis.

### Surface

Use the surface family to establish routine container hierarchy:

- `surface`
- `surfaceDim`
- `surfaceBright`
- `surfaceContainerLowest`
- `surfaceContainerLow`
- `surfaceContainer`
- `surfaceContainerHigh`
- `surfaceContainerHighest`
- `onSurface`
- `onSurfaceVariant`
- `outline`
- `outlineVariant`

Prefer surface-role changes, spacing, and containment over inventing arbitrary gray cards.

### Extended roles

Use these only when the design genuinely needs them:

- `primaryFixed`, `primaryFixedDim`, `onPrimaryFixed`, `onPrimaryFixedVariant` (and the secondary/tertiary equivalents): fixed accents that keep the same tone in light and dark theme. Use for content that must not change with theme, not as a general palette.
- `inverseSurface`, `inverseOnSurface`, `inversePrimary`: high-contrast inverted surfaces such as snackbars.
- `scrim`: the dimming layer behind modal surfaces. `shadow`: shadow colour only; never a fill.
- `surfaceTint`: tint source for tonal elevation in older/compat implementations; prefer `surfaceContainer*` roles for new work.
- Warning and success have no standard M3 role. Define them as custom roles (with their own `on*` and container pairs) generated through the same tonal process; do not borrow `error` or `tertiary` for them.

### Error

Use `error`, `onError`, `errorContainer`, and `onErrorContainer` for actual error or destructive semantics. Do not use error colors merely to attract attention.

## Contrast levels

Generated schemes come in standard, medium, and high contrast. Support the user's system contrast preference where the platform exposes it, and test the high-contrast scheme for custom roles too.

## State layers

Interaction state is a translucent overlay of the content colour (`onSurface`, `onPrimary`, and so on) on the container, not a hand-picked darker colour. Reference opacities:

| State | Overlay opacity |
|---|---|
| Hover | 8% |
| Focus | 12% |
| Pressed | 12% |
| Dragged | 16% |
| Disabled | content 38%, container 12% (of `onSurface`) |

Hover, focus, pressed, and dragged values were checked against the official Material Web system tokens (`md-sys-state`, design system v0.192, 2026-12-05); older M3 material and many third-party guides still list focus/pressed as 10%. The disabled values (38% content, 12% container) were not re-checked. Re-verify before quoting exact values in a handoff. Focus must remain visible beyond the overlay (a focus indicator, not only a tint).

## Rules

- Pair `on*` roles with their intended background/container roles.
- Use semantic roles in screen specifications instead of raw hex values.
- Literal values belong inside the project’s token implementation, not scattered across screens.
- Verify hierarchy in light and dark themes.
- Verify contrast after brand customization.
- Dynamic color is a theme input, not permission to bypass brand or accessibility review.
- Avoid high-chroma color over large areas when it harms readability or hierarchy.
- Do not communicate selected, error, warning, or success state with color alone.
- Do not assume a specific default Material purple is required for Material 3.

## Handoff example

Prefer:

``` text
Screen background: surface
Primary text: onSurface
Secondary text: onSurfaceVariant
Primary CTA: primary + onPrimary
Section container: surfaceContainer
Subtle divider: outlineVariant
Error region: errorContainer + onErrorContainer
```

Avoid:

``` text
Background: #F7F7F7
Card: #FFFFFF
Purple: #6750A4
```

unless those literals are generated from the project’s token system.

## Review questions

- Is every important color tied to a semantic role?
- Are content/background pairs intentional?
- Does dark theme preserve hierarchy?
- Are selected and error states understandable without color?
- Is primary color scarce enough to preserve emphasis?
