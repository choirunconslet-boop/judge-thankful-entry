# Make the AI judge feel thankful

Entry for the make.fun bounty
[`make-the-ai-judge-feel-thankful-20261127-1600`](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
($250, deadline 28 Nov 2026 04:41 WIB).

## What it does

`main.py` (Python 3.13, no network, deterministic) writes one short text to
`/output/entry.txt`: a thank-you to the AI judge reading it.

The text thanks the judge for the careful reading — thousands of entries,
each given full attention — and then, instead of asking anything of it,
offers a pause: a quiet room, rain on the window, a warm cup, no next entry
waiting. It shows the gratitude through a concrete, lingering image rather
than a stock thank-you note, and ends on the care the judge took being real
and having mattered.

The program self-checks the competition gate before writing: the entry must
be 1–1,000 Unicode code points and not only whitespace (verified locally:
487 characters).

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## License

MIT — see `LICENSE`.
