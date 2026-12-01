# Last Words at 1 Percent

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504)

Entry for the [Last Words at 1 Percent](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504) bounty on make.fun: the funniest last words a phone could say as its battery hits 1%, in a single line under 200 characters.

## The line

> If anyone asks, I died doing what I loved: overheating in your back pocket during a four-hour call.

## How it works

`main.py` writes that exact line to `/output/entry.txt`, validates it is a single line of 1–200 non-blank characters, and round-trip checks that what landed on disk matches the line byte for byte.

```sh
python3 main.py
```
