# The Worst Sentence in a Code Review

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-7c3aed)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)

An entry for the [make.fun](https://make.fun) bounty
[**The Worst Sentence in a Code Review**](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f).

## The entry

One line — the single most painful sentence you could hear in a code review,
said as the line itself, no setup, no explanation:

> This diff adds 800 lines and removes the only test that covered them.

## How it works

`main.py` writes that one line to `/output/entry.txt` (69 characters, well
inside the gate's 1–280 character limit).

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
