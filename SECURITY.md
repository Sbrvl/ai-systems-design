# Security policy

## What this project runs on your machine

The `ai-systems-design` plugin is prompt text only: skills written in Markdown. It ships
no hooks, no executables and no MCP servers, so installing it cannot run code. The skills
ask Claude to read and write files in your project (pipeline artifacts under folders such
as `upwork/`), always through Claude Code's normal permission prompts.

Add-on plugins listed in the marketplace come from their own authors and are pinned to a
commit. Review an add-on before installing it, as you would any dependency.

## Reporting a vulnerability

Please report privately through GitHub: **Security > Report a vulnerability** on this
repository. Do not open a public issue. You can expect a first reply within 7 days.

## Secrets

CI runs [gitleaks](https://github.com/gitleaks/gitleaks) over the full history on every
push and pull request. If you find a credential in this repository, report it as above.
