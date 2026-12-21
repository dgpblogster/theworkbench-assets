# Cover sources

Each `cover-*.html` here is the source for the matching PNG in `covers/`. They are
1200x630 artboards on the series template: dark navy, the `// The Workbench` brand
line, a kicker, a big title, a subtitle, and a small diagram that tells the article's
story in two panels.

## Building a cover

1. Copy the closest existing source and rename it for the new post.
2. Swap the kicker, title, subtitle, and diagram nodes.
3. Render:
   `msedge --headless=new --screenshot=covers/cover-NN-slug.png --window-size=1200,630 --virtual-time-budget=8000 "file:///.../covers/src/cover-NN-slug.html"`
4. Commit the HTML and the PNG together, one commit per cover change, message
   naming the post.

The blog hotlinks the PNGs from this repo (raw.githubusercontent.com), so a pushed
change to a PNG is live on the blog immediately. Branch protection blocks force
pushes and deletions; history is linear.

## Accent colour by year

The accent rotates once a year. The navy family never changes; only the accent does,
and it is what dates a cover to its year. **Do not re-render earlier years' covers when
the accent rotates.** A 2026 cover staying cyan is the point: scroll the archive and you
can see the eras.

| Year | Accent              | Soft accent | Notes                                   |
|------|---------------------|-------------|-----------------------------------------|
| 2026 | `#1AA0E6` cyan      | `#6CC6F2`   | Launch palette, from the Aug 2026 rebrand |
| 2027 | `#E0A82E` amber     | `#F5CE7A`   | From the first 2027 post onward          |

When starting a new cover, copy the closest source **from the same year**. Copying across
a year boundary means swapping three values: the accent, the soft accent, and the
`rgba(...)` tints (2026 `26,160,230` -> 2027 `224,168,46`).

One composition note for amber: it is also the universal colour for *caution*. Give the
accent to the box that carries the warning or the gotcha, not to the box that carries the
good news, or a reader skimming at thumbnail size will read the cover backwards.

The site theme's accent rotates with the covers, but it is a separate change in
`theme/the-workbench.xml` and it applies site-wide the moment it is deployed.
