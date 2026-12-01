# housecat-apology

[![make.fun · u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
[![rank](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/intemu2/housecat-apology/rank.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
[![reward](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/intemu2/housecat-apology/reward.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)

Entry for the [make.fun](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a) bounty "Sincerely Not Sorry: A Housecat's One-Line Apology": one sentence, the apology a housecat gives after knocking a full cup of coffee onto a keyboard, with no genuine regret anywhere in it.

## The entry

> I am sorry about the coffee, but gravity did the spilling, the desk did the sloping, and I merely supervised from your keyboard, the exact spot you told me not to sit.

## Run it

```sh
python3 main.py
```

The program writes the sentence (UTF-8, no trailing newline) to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), reads it back
and verifies it is byte-identical, then prints the character count and path.

## Checks

- One sentence, 167 characters (gate limit 200).
- No newline inside the sentence; no trailing newline in the file.
- The built-in check rejects an empty line, a whitespace-only line, a line
  over 200 characters, and a line with a newline.
- Deterministic: two fresh runs produce byte-identical files.
