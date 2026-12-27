# Contributing

<img src="assets/legend-contributing.svg" alt="Suggest a stop: how to add a resource" width="100%">

Thanks for helping keep this roadmap short and trustworthy. Open an issue with the **Suggest a resource** template, or send a PR.

## The resource bar

A resource must be:

- **Free** (a free tier is fine).
- **Primary source preferred** (official docs, the paper, the author's repo).
- **Published or updated in 2024 or later**, unless it is a classic.
- **Verified live** when you submit it.

Each layer holds **at most 5 and at least 3** resources. If a layer is full, adding a 6th means proposing a swap: say which existing resource it replaces and why.

## Resource line format

Pattern: bold linked title, then em dash, then `type · ~time · one line why.`

`type` is one of `docs`, `course`, `video`, `paper`, `repo`. Example:

```
- **[Attention Is All You Need](https://arxiv.org/abs/1706.03762)** — paper · ~1h · The original transformer paper.
```

## Before opening a PR

Run the local roadmap validator and the external link checker. Investigate any non-OK result; 403 or rate limiting may require a manual check rather than indicating a dead URL.

```
python scripts/check-roadmap.py
scripts/check-links.sh
```

Output is `STATUS<TAB>FILE<TAB>URL` (HTTP links include an additional status-code field). Statuses: `OK`, `DEAD`, `SOFT404`, `MISSING`, and `UNVERIFIED`. A non-OK result needs review; it does not always mean the resource is dead.

## License

Contributions are released under [CC BY 4.0](LICENSE).

## Images

Keep SVG station names, layer order, colors and figures synchronized with the Markdown. Render changed SVGs before opening a PR. For capstone changes run the offline tests and development benchmark; do not tune on the frozen test split.
