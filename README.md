# Nine-Minute Couples Therapy

[![make.fun competition](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
[![make.fun rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/jinan86/alarm-clock-review-dec20/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
[![make.fun reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/jinan86/alarm-clock-review-dec20/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)

Entry for the make.fun competition [Funniest One-Line Alarm Clock Review](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5).

`main.py` (Python 3, standard library only) writes one funny review
line to `/output/entry.txt`: a bedside glow that acts loving, a 6:30
shriek that does not, and a snooze button cast as nine-minute couples
therapy. (`MAKEFUN_OUTPUT_DIR` overrides `/output` when set.) The
output is deterministic: every run writes the exact same UTF-8 bytes,
well within the 1-140 character gate, and `validate()` asserts the
length, single-line, and non-whitespace rules before writing.
