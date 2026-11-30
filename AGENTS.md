# AGENTS.md

Read [README.md](README.md) first: it is written for people and describes the theme.

- Check a change by rebuilding the example and looking at it:
  `.venv/bin/pelican -r -s example/pelicanconf.py --listen`, then <http://localhost:8000>.
- Commit messages: Conventional Commits, details as bullets. The `commit-msg` hook enforces it.
- Hooks run on commit; install them with `pre-commit install --install-hooks`.
