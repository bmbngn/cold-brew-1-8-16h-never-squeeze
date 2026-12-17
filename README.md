# 1:8 for 16 hours, never squeeze: 100g coffee to 800g water, served 1:1

[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/bmbngn/cold-brew-1-8-16h-never-squeeze/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/bmbngn/cold-brew-1-8-16h-never-squeeze/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

A single-file Python program (`main.py`, standard library only) that writes
one 178-character cold brew concentrate recipe to `/output/entry.txt`: 100g
of coffee ground coarse as raw sugar in 800g of cold filtered water (an
exact 1:8 concentrate), stirred 10 seconds, lidded and steeped 16 hours in
the fridge, paper-filtered without ever squeezing the grounds — the
squeeze is named as the bitterness — then served diluted 1:1 on ice. The
program validates the 180-character gate, asserts every required part of
the brief is present, and checks the ratio arithmetic (100g:800g really is
1:8; 1:1 dilution lands near 1:16 in the glass) before writing, and is
deterministic.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py /tmp/e.txt # local test override
```

## Why these numbers

Each number defends the next. A 1:8 concentrate is strong enough to dilute
1:1 and still taste like coffee once the ice melts. "Coarse as raw sugar"
is a grind cue a beginner can see, and coarse particles extract evenly
over a long cold steep instead of turning harsh. Sixteen covered hours in
the fridge is the classic concentrate window: full extraction, clean cup,
same result twice. And the secret is the move home brewers get wrong —
squeezing the paper filter forces bitter fines through; letting it drip
keeps the concentrate sweet.
