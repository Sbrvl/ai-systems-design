# Contributing

Thanks for helping. This repo has three parts: the plugin (`plugins/ai-systems-design`),
the Python tooling that validates and evaluates it (`tooling/`), and the docs site
(`site/`). The full guide, including how to write a new skill and its evals, lives in
[docs/contributing.md](docs/contributing.md) once the plugin layout lands.

## Ground rules

- One focused change per pull request, with a test plan in the description.
- `make check` must pass locally before you open a PR; CI runs the same checks.
- Use [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `docs:`, `chore:`).
- Never commit secrets or personal data. `.env.example` lists every variable; your real
  values go in `.env`, which is ignored.
- New skills need evals: at least one case where the skill should fire and one where it
  should not.
