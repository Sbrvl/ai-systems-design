# Blockers that need the owner

| # | Blocker | Exact action | Unblocks |
|---|---|---|---|
| 1 | `oss-main` must replace `main` | Approve a force-push of `oss-main` to `main`. Before it runs: `git tag archive/pre-oss main && git bundle create ../ai-systems-design-pre-oss.bundle --all` (kept locally, never pushed). | Publishing with clean history |
| 2 | LLM eval workflow has no credential | GitHub > repo Settings > Secrets and variables > Actions > New repository secret `ANTHROPIC_API_KEY` (create a dedicated key with a monthly spend limit at console.anthropic.com > API keys). | The scheduled `evals` workflow; until then it skips with a notice |
| 3 | GitHub Pages source | Settings > Pages > Build and deployment > Source: GitHub Actions. | Docs site deploys |
| 4 | Going public | Only after 1-3: Settings > General > Danger zone > Change visibility > Public. Then enable Settings > Code security > Secret scanning and Push protection. | Everything public |

No keys need revoking for this repo: no secret was ever committed (see the security report in `docs/plan.md`).
