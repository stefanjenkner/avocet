<p align="center">
  <img src="example/content/images/logo.svg" alt="" width="120" height="150">
</p>

<h1 align="center">Avocet</h1>
<p align="center">A minimalist <a href="https://getpelican.com">Pelican</a> theme.</p>

## Goals

- Fixed sidebar, single content column, red accent, light theme.
- Cheap to keep alive.
- No build step and no libraries to keep updated.
- No runtime dependencies beyond Pelican and Jinja.
- One stylesheet, built on CSS custom properties and commented for readers.
- Works without JavaScript.

## Non-goals

- Analytics and advertising in the templates.

## Accessibility

The theme targets WCAG 2.2 AA. Body text, hover links, focus rings and social
chips are checked against their backgrounds; prose links stay underlined so colour
is not the only cue. GitLab and Matrix use a dark glyph on their light brand colours.

## Testing the example

`example/` is a throwaway Pelican site that renders the theme while you work on it.
It is not published.

Install Pelican into a local virtual environment. The version matches the one the
theme is developed against:

```sh
python3 -m venv .venv
.venv/bin/pip install "pelican[markdown]==4.12.0"
```

Build the site once:

```sh
.venv/bin/pelican -s example/pelicanconf.py
```

Or build, serve, and rebuild on every save:

```sh
.venv/bin/pelican -r -s example/pelicanconf.py --listen
```

Then open <http://localhost:8000>.

## Checks

Two linters run in [CI](.github/workflows/checks.yml) and, through `pre-commit`,
before each commit:

- **Vale** checks the prose. The local rules are in `.vale/styles/Avocet`, the
  accepted technical terms are in `.vale/styles/config/vocabularies/Avocet`, and
  the built-in style supplies spelling and repeated-word checks. No style packages
  are downloaded.
- **html-validate** checks the most recent build in `example/output`. The hook
  does not rebuild the site, so build it first with the command above; CI builds
  a fresh copy before validating.

Install the hooks once:

```sh
pre-commit install --install-hooks
```

Run every hook once with `pre-commit run --all-files`.

You need `pre-commit` itself (`pip install pre-commit` or `brew install pre-commit`).
The Vale hook builds Vale with Go, so `go` must be on your `PATH`; the
html-validate hook needs Node. `pre-commit` keeps both in its own environments.

## Credits

- Brand icons come from [Simple Icons](https://simpleicons.org), released under
  [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). The GitHub,
  Mastodon, RSS, Codeberg, GitLab, Matrix, Reddit, YouTube, X and Bluesky icons
  match Simple Icons 16.39.0. Each logo remains a trademark of its owner.
- The envelope and pager arrow icons are custom line drawings for Avocet.
- Source Sans 3 (© 2010–2024 Adobe) and JetBrains Mono (© 2020 The JetBrains Mono
  Project Authors) are bundled under the SIL Open Font License 1.1. See
  `static/fonts/`.

## License

MIT. See `LICENSE`.

## Contributing

Open an issue before a pull request. Changes to the look need a screenshot.
