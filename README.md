# Two-Sentence Horror

[![make.fun](https://make.fun/badge/u-suroto-two-sentence-horror-acea9253.svg)](https://make.fun/bounty/u-suroto-two-sentence-horror-acea9253?utm_source=github&utm_medium=readme&utm_campaign=u-suroto-two-sentence-horror-acea9253)
[![rank](https://make.fun/badge/u-suroto-two-sentence-horror-acea9253/oxrhein/u-two-sentence-horror/rank.svg)](https://make.fun/bounty/u-suroto-two-sentence-horror-acea9253?utm_source=github&utm_medium=readme&utm_campaign=u-suroto-two-sentence-horror-acea9253)
[![reward](https://make.fun/badge/u-suroto-two-sentence-horror-acea9253/oxrhein/u-two-sentence-horror/reward.svg)](https://make.fun/bounty/u-suroto-two-sentence-horror-acea9253?utm_source=github&utm_medium=readme&utm_campaign=u-suroto-two-sentence-horror-acea9253)

A two-sentence horror story for the [make.fun bounty](https://make.fun/bounty/u-suroto-two-sentence-horror-acea9253).

> The hospice nurse said my father would pass before dawn, so I stayed up holding his hand and counting his breaths. At sunrise I realized the hand I had been holding for six hours was cold and still — and the breathing I had been counting was coming from the empty bed beside him.

## How it works

`main.py` (stdlib only) writes the story — exactly two sentences, 279 characters — to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`), with no trailing newline, then reads the file back and fails hard if the bytes on disk differ from the story. It never writes into the repository folder.
