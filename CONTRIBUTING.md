# Contributing

1. Create `skills/<kebab-case-name>/SKILL.md`. The `name` in the frontmatter must equal the folder name.
2. The `description` says what the skill does and starts the trigger with "Use when ...". Keep it under 1024 characters.
3. Put code in `scripts/` (standard library only), data in `assets/`, longer notes in `references/`.
4. Run `python3 scripts/validate_skills.py .` and `python3 -m unittest discover -s tests` before opening a pull request.
