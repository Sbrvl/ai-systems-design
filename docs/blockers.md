# Blockers that need the owner

| # | Blocker | Exact action | Unblocks |
|---|---|---|---|
| 1 | Publishing with clean history | Choose one (see below), then tell the agent. | Going public |
| 2 | LLM eval workflow has no credential | GitHub > repo Settings > Secrets and variables > Actions > New repository secret `ANTHROPIC_API_KEY`. Create a dedicated key with a monthly spend limit at console.anthropic.com > Settings > API keys. | The `evals` workflow; until then it skips with a notice |
| 3 | GitHub Pages source | Settings > Pages > Build and deployment > Source: GitHub Actions. | Docs site deploys |
| 4 | Going public | Only after 1-3: Settings > General > Danger zone > Change visibility > Public. Then Settings > Code security: enable Private vulnerability reporting (SECURITY.md points to it), Secret scanning and Push protection. | Everything public |

No keys need revoking for this repo: no secret was ever committed (security report in
[plan.md](plan.md)).

## Option for blocker 1

The old history (6 commits) and the first pushes of the new branches carry a personal
university email in the author and committer fields, plus content that does not ship
(personal proof points, a private Notion database id; neither is a credential). On GitHub,
force-pushing `main` does **not** remove old commits: they stay fetchable by SHA and through
"force-pushed" events in PR timelines.

- **A. New public repository (recommended, zero residue).** Create an empty public repo,
  then from this checkout: `git push <new-remote> oss-main:main`. The old repo stays
  private as the archive. Trade-off: the reviewed PR threads stay in the private repo; link
  them from the new README only if you make the old repo public later, which you should not.
- **B. Keep this repository.** Back up first (`git tag archive/pre-oss main && git bundle
  create ../ai-systems-design-pre-oss.bundle --all`, kept locally), approve the agent's
  force-push of `oss-main` to `main` and deletion of every other branch, then open a GitHub
  Support request ("remove cached views and unreachable commits after a history rewrite")
  and wait for confirmation before flipping to public. Keeps the PR review history visible.
