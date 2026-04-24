# Contributing

Thanks for helping.

## Ground rules

- One focused change per pull request, with a test plan in the description.
- Use [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `docs:`, `chore:`).
- Never commit secrets or personal data. `.env.example` lists every variable; your real
  values go in `.env`, which is ignored. Run `pre-commit install` once so gitleaks checks
  each commit locally; CI runs it again on every pull request.
- Run `make dev` once, then `make check` before you push: it runs ruff, mypy, pytest and
  `aisd validate` (skill frontmatter and size, links, privacy, add-on references, context
  budget). After changing an add-on pin in `marketplace.json`, run `make lock`.
- New skills need evals: at least one case where the skill should fire and one where it
  should not.
