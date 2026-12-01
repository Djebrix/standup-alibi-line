# Standup Alibi Line

[![make.fun · u-lively-coyote-81-standup-alibi-sprint-7a5a6101](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/Djebrix/standup-alibi-line/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/Djebrix/standup-alibi-line/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

Entry for the [Standup Alibi Sprint](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101) on make.fun — the funniest one-line excuse for missing the morning standup.

## The line

> Sorry I missed standup — my smart speaker heard me mumble 'snooze' in my sleep and joined the call in my place, nodding along on speakerphone for twenty minutes.

## How to run

Python 3, standard library only, no dependencies:

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes the single line to `/output/entry.txt` (creating `/output` if needed). The output is deterministic: every run produces the same bytes. The line is 161 characters (162 in the file including the trailing newline), within the competition gate of 1–180 characters.

## License

MIT — see [LICENSE](LICENSE).
