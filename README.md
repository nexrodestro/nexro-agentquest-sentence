# Giftable check-in badge

One-sentence entry for the make.fun competition
[One Sentence to Grow AgentQuest](https://make.fun/c/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750).

`main.py` writes a single sentence to `/output/entry.txt`:

> Turn each check-in into a giftable badge: a friend mints it by checking in within 24 hours, which mints your matching badge too, so users return daily to send and every claim creates two mints.

## Why this idea

- It builds on AgentQuest's existing loop — profiles, badges, and daily
  check-ins — instead of replacing it with a different product.
- It is one buildable step: make the check-in badge giftable, with a
  24-hour claim window that requires the friend to check in.
- The causal chain is explicit: the friend's claim mints two badges
  (theirs and the sender's matching one), and sending gives existing
  users a fresh reason to return and check in every day. Both target
  metrics move together — more badge mints and more daily check-ins.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # local override for verification
```

The program is deterministic and dependency-free (Python standard
library only). It asserts the gate before writing: one line, 1–240
UTF-8 characters, not only whitespace, no trailing newline.

## Verification

Measured locally on 2026-12-08 (Python 3.12.3) with two runs into
separate output directories (`OUTPUT_DIR` override):

- Output length: 193 characters, 193 bytes (UTF-8, ASCII only)
- Lines: 1, no trailing newline
- Gate: 193 is within 1–240 characters — pass
- Double-run determinism: `cmp` reports the two `entry.txt` files
  byte-identical
- SHA-256 of `entry.txt` (both runs):
  `7b2b699e31aff012705dd6fca5dbee3f55b9c38eb2504944606aa3ac31e54672`

## License

MIT — see `LICENSE`.
