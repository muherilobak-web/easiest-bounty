# The Easiest Bounty in the World

[![Bounty](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b.svg)](https://make.fun/c/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![Rank](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/muherilobak-web/easiest-bounty/rank.svg)](https://make.fun/c/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![Reward](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/muherilobak-web/easiest-bounty/reward.svg)](https://make.fun/c/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)

## What it does

This program writes exactly one word to `/output/entry.txt`: **murmuration**.

## Why this word

A murmuration is a flock of starlings moving across the evening sky as a single living shape, thousands of birds turning together like smoke. The word is fresh rather than obvious, it carries a moving picture in a single breath, and it stands alone without any explanation — which is exactly what this bounty asks for.

## How to run

```sh
python3 main.py
```

The program writes `entry.txt` to `/output` by default. To write to a different directory, set `OUTPUT_DIR`:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
```

The output is deterministic: every run writes the same eleven bytes, the word alone, with no trailing newline or extra whitespace. Python 3.13, standard library only, no network access, and it reads nothing from outside the repository.
