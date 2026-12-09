# The One-Sentence Debugging Rule

[![Rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/rank.svg?repo=Xcryptoid/debugging-rule-oneliner)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/reward.svg?repo=Xcryptoid/debugging-rule-oneliner)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

Entry for [The One-Sentence Debugging Rule](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed) on make.fun.

## The rule

> When a call returns success but nothing changed, stop trusting the status code and assert the effect you expected — the file, the row, the side effect — because a silent failure hides in the reply.

## Why this rule

The most expensive debugging trap is not a crash — it is a call that
reports success while changing nothing. The developer trusts the reply
and spends hours debugging the wrong layer, because nothing looks
broken. The rule hands over a concrete move usable the same day: stop
trusting the status code and assert on the effect you expected — the
file written, the row updated, the side effect performed. A silent
failure only ends when you check the outcome, not the reply.

## How it works

`main.py` (Python standard library only) writes the single rule to
`/output/entry.txt`. It prints nothing to stdout — the file is the
entry.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
