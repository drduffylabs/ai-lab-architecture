# AGENTS.md

Instructions for any AI coding agent working in this repository.

## Purpose
This is a documentation-first teaching repo. Accuracy beats volume.

## Rules
- Every factual claim about a standard or product must trace to a link in `docs/sources.md`. Add the source when you add the claim.
- Never add real account IDs, tenant IDs, keys, tokens, email addresses, phone numbers, or company or client names. Use placeholders like `<tenant-a>` and `${SECRET_REF}`.
- Run `python3 scripts/validate_skills.py` after changing anything in `skills/`.
- Run `python3 scripts/scan_repo.py` before committing.
- Keep each doc under about 300 lines. Prefer tables for comparisons.
- Mark preview features as "(preview)".

## Layout
- `docs/` teaching content, numbered in reading order
- `skills/` Agent Skills examples; folder name must equal the `name` field
- `config/` placeholder configuration only
- `scripts/` standard-library Python only
