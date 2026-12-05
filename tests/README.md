# Tests

Two layers with different guarantees.

## 1. Static validation (CI)

```bash
python tests/validate_skill.py
```

Checks: frontmatter and semantic version, changelog entry for that version, reference routing, `skill-files.txt` and `skill-files.sha256` consistency, installer coverage (`MD3_SKILL_REPO`, checksum verification), content hygiene (no collapsed lists, English-only references, no personal notes), and a **grader self-test** (known-good fixtures must pass, known-bad must fail).

This proves the package is consistent. It does not prove an agent follows the skill.

After changing any file listed in `skill-files.txt`, regenerate the integrity manifest:

```bash
python tests/update_checksums.py
```

## 2. Behavioral evaluation (manual run)

Each file in `tests/cases/` has a prompt, expected decisions, failure signals, and an **Automated checks** JSON block.

1. Run each case prompt with the skill enabled and with it disabled (same model, same settings, ideally 3+ runs each).
2. Save each response as `<case-name>.md`, for example `responses/with-skill/01-settings-screen.md`.
3. Grade:

```bash
python tests/grade_responses.py responses/with-skill --baseline responses/without-skill -v
```

The grader lists each failed check. Pattern checks are deliberately coarse; they catch obvious regressions and missing topics, and they can be fooled by keyword stuffing.

### Manual rubric (for results that matter)

Score each response 0–2 per dimension, using the same criteria as the Self-audit table in `SKILL.md`: component semantics, hierarchy, token discipline, adaptive reasoning, states/feedback, accessibility, expressive restraint. Record the model, date, skill version, and run count next to the scores.

A change to the skill is a regression when the with-skill score drops, or when the margin over baseline shrinks, on two or more runs of the same case.

### Adding a case

Add `tests/cases/NN-name.md` with Prompt, Expected decisions, Failure signals, and an Automated checks block; add a passing and a failing fixture under `tests/fixtures/` so the grader self-test covers it.
