Title: Markup reference
Date: 2026-11-28 10:00
Category: Notes
Tags: pelican, css, theming
Slug: markup-reference
Summary: A single page covering headings, code, tables, quotes, lists and figures, used to review the theme against real markup.

This page is not an article about anything. It exists so the theme can be reviewed
against real markup: headings, code, tables, quotes, lists and footnotes.

[TOC]

## Headings

The heading scale is weight 300 with a tight line height, and a fluid size that tops
out at 2.4rem on wide screens.

### Third level

Body text is Source Sans 3 at roughly 1rem, with a line height of 1.6, which reads well over
long paragraphs.

#### Fourth level

##### Fifth level

## Code

Inline `code` keeps the bordered chip, and takes its colour from the same token as the
highlighted keywords.

```python
from pathlib import Path


def build(source: Path, target: Path) -> None:
    """Copy every file, keeping the tree shape."""
    for path in source.rglob("*"):
        if path.is_file():
            destination = target / path.relative_to(source)
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(path.read_bytes())
```

Shell blocks look like this:

```sh
pelican -s example/pelicanconf.py --listen
```

## Tables

| Aspect | American avocet | Pied avocet |
|---|---|---|
| Scientific name | Recurvirostra americana | Recurvirostra avosetta |
| Range | Western and central North America | Europe, western and central Asia, parts of Africa |
| Wintering | Gulf and Pacific coasts, south to Mexico | Partly migratory, southern birds resident |
| Breeding plumage | Rusty orange head and neck | Black and white |
| Length | 40–51 cm | 42–46 cm |
| Bill | Black and upturned, shorter and more strongly curved in females | Long, black and upturned |

The pied avocet is the emblem of the RSPB; it returned to breed in Britain in 1947.

## Quotes and lists

> A theme is maintained when the cost of changing it is lower than the cost of
> leaving it alone.

- Sidebar on the left above 48rem
- Single content column, 47.5rem wide
- Light, with no theme switch to maintain[^1]

[^1]: The theme ships no JavaScript.

## Figures

Figure captions sit under the image in muted italic:

<figure>
  <img src="/images/logo.svg" alt="The Avocet placeholder logo" width="96" height="120">
  <figcaption>The placeholder logo, used only in this example site.</figcaption>
</figure>
