# Changelog

All notable changes to this project are documented here.

The project follows semantic versioning for changes to the skill’s operational behavior.

## Unreleased

### 変更（スキル名の統一）
- スキル名の規則を「単語の区切りは `-`、末尾は `-skill`、名前から用途が分かること」に統一した。`name`・ディレクトリ名・参照を次のとおり改名。
  - `material-design-3-ui` → `material-design-3-ui-skill`
- 導入済みの旧名フォルダは残るため、手動で削除するか skills-updater（旧名の自動削除に対応）で更新する。

## [1.2.0] - 2026-12-05

### Added

- `references/implementation-examples.md`: Compose and web (CSS tokens, state layers, reduced motion) patterns.
- Color: extended roles, contrast levels, and state-layer opacities. Spacing: density and RTL/localization.
- Accessibility: per-platform target table (Android, iOS, WCAG 2.2) and WCAG 2.2 additions.
- `SKILL.md`: "When you cannot verify" protocol and explicit criteria for a self-audit score of `2`.
- Evaluation tooling: machine-checkable criteria in every case, `tests/grade_responses.py` (with-skill vs baseline comparison), pass/fail fixtures that self-test the grader.
- `skill-files.sha256` integrity manifest (`tests/update_checksums.py`), verified by both installers.

### Changed

- State-layer focus/pressed opacity corrected to 12% (verified against official Material Web tokens); WCAG 2.2 AA criteria checked against w3.org.
- Installers read `MD3_SKILL_REPO` (default: this repository) instead of a hardcoded upstream, validate repo/ref input, and recommend pinning a release tag.
- ExpressiveUI reference is now clearly labelled third-party and partly unverified; personal workspace notes removed; other files no longer call it "proven".
- Fixed bullet and numbered lists that had collapsed onto single lines across the references.
- Validator reads the version from `SKILL.md`, checks the changelog, checksums, content hygiene, and the grader.

## [1.1.1] - 2026-10-01

### Changed

- Clarified product and component decision steps in `SKILL.md` for easier scanning.
- Hardened both installers against unsafe or symlinked package paths.
- Handled CRLF and commented manifests in the Bash installer and corrected forced symlink-to-copy updates.

## \[1.1.0\] - 2026-08-17

### Added

- Progressive-disclosure `references/` architecture.
- Dedicated references for color, typography, shape/elevation, spacing/layout, component selection, navigation, forms/input, feedback/overlays, adaptive design, accessibility, motion, M3 Expressive, and anti-patterns.
- Explicit reference-routing table in `SKILL.md`.
- Eight-category UI self-audit with approval guardrails.
- `skill-files.txt` package manifest for cross-agent installation.
- Behavioral evaluation cases under `tests/cases/`.
- Static repository/skill validator.
- GitHub Actions validation workflow.

### Changed

- Refactored `SKILL.md` from a monolithic reference into a smaller operational decision engine.
- Version-sensitive implementation guidance now avoids hardcoding library versions unless verified.
- Cross-agent installers now distribute the complete skill package, including referenced files, rather than only `SKILL.md`.
- README installation and architecture documentation updated for the v1.1 package.

### Compatibility

Supported global installation targets: - Claude Code - OpenAI Codex - Google Antigravity - Kiro - OpenCode - Hermes Agent - OpenClaw

## \[1.0.0\] - 2026-08-17

### Added

- Initial Material Design 3 UI/UX `SKILL.md`.
- Material You and Material 3 Expressive guidance.
- Component, adaptive, accessibility, motion, and anti-pattern rules.
- Cross-platform Bash and PowerShell installers/uninstallers.
- README, MIT License, contributing guide, issue templates, and pull-request template.
