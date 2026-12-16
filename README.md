# The 3 A.M. Outage Status Page: One Calm Line

[![make.fun bounty](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c.svg)](https://make.fun/c/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/rorkyendo/three-am-outage-one-calm-line/rank.svg)](https://make.fun/c/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/rorkyendo/three-am-outage-one-calm-line/reward.svg)](https://make.fun/c/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Entry for the make.fun bounty
[The 3 A.M. Outage Status Page: One Calm Line](https://make.fun/c/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c):
the one sentence, 140 characters or fewer, that the outage status
page posts at 3 A.M. — calm, funny, sharp, and steadying instead of
scary.

## The line

> 3 a.m. status: production's down, not doomed — the pager worked,
> engineers are on it, coffee's stronger than the panic; update in 30 min.

137 characters, one sentence. How it earns its keep:

- **Names the moment.** "3 a.m. status: production's down" is the
  whole incident in five words — nobody has to guess what happened
  or when.
- **Calm before comedy.** "not doomed" answers the reader's real
  3 A.M. question (how bad is this?) in the same breath that breaks
  the bad news.
- **Particular to the night shift.** "the pager worked" is the joke
  only an on-call rotation tells: the alerting did its job, the
  humans are up. It reassures by showing the system around the
  outage still functions.
- **A steadying laugh.** "coffee's stronger than the panic" admits
  the fear, then out-ranks it with the night shift's actual fuel.
- **Honest and useful.** It does not pretend the fix is in:
  "engineers are on it" says what is being done, and "update in
  30 min" gives the nervous reader a time to come back instead of
  a reason to refresh.

## Run

```sh
python3 main.py                     # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt
cat out/entry.txt
```

Standard library only, no network, no input files. `main.py`
validates the line against the competition gate (1–140 characters,
non-blank UTF-8) before writing it.

## Layout

```
main.py               entrypoint: validates and writes entry.txt
.makefun/owner.json   make.fun wallet claim file
LICENSE               MIT
```

## License

MIT — see `LICENSE`.
